#!/usr/bin/env python3
"""Release builder for MiaUI Extended Extreme (Anbernic RG35XX OG).

Packages:
  1. release/MiaUI-Extended-Extreme_v<ver>.zip  (native non-destructive Updater.pak)
     - Extreme KERNEL (Linux 3.10.37, HZ=100) + 30 USB/Wi-Fi modules
     - System binaries (minui.elf, minarch.elf with Wave 10 IO_Job hotfix,
       libmsettings.so, ringlog.elf, miaui-web-manager, system scripts)
     - All 20 Libretro cores from build/cores/ (incl. Sega Saturn, PSP,
       experimental ppsspp_xtreme, N64, Dreamcast, PSX, Arcade, and 12 2D cores)
     - 10 GLSL shaders & curated 640x480 overlays (keep-existing protection)
     - Emulator launchers, configs (1488/400 MHz defaults on heavy cores) & dirs
     - Deletes /userdata/Profile/debug_log_enable so Debug Log starts OFF
  2. release/MiaUI-Extended-Extreme-src_v<ver>.tar.gz (anonymized GPL source archive)
  3. release/SHA256SUMS.txt

Excludes any unreleased store add-on files or references.
"""
import argparse
import datetime
import gzip
import hashlib
import io
import json
import pathlib
import re
import stat
import subprocess
import tarfile
import tempfile
import zipfile
import zlib

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
DEFAULT_SOURCE_DIR = REPO_ROOT.parent / "RG35XX"
DETERMINISTIC_MTIME = 1798416000  # 2026-12-28 UTC
EXTREME_UIMAGE_SHA256 = "b0a1811e6e4872f414a7b7a160ad98b02c80f0ec5cfe935460c2754beb43cc2a"
MINARCH_EXPECTED_MD5 = "8cdf13349a485835f711f524080a382e"
EXPECTED_VERMAGIC = b"vermagic=3.10.37 SMP preempt mod_unload ARMv7 p2v8 "

EMU_CFG_SPECS = [
    ("PS.pak/default.cfg", 420),
    ("PSP.pak/launch.sh", 493),
    ("PSP.pak/default.cfg", 420),
    ("FLY.pak/default.cfg", 420),
    ("N64.pak/default.cfg", 420),
    ("SS.pak/launch.sh", 493),
    ("SS.pak/default.cfg", 420),
    ("MD.pak/launch.sh", 493),
    ("VB.pak/launch.sh", 493),
    ("MAME2003P.pak/launch.sh", 493),
    ("MAME2003P.pak/default.cfg", 420),
    ("FBANEO.pak/launch.sh", 493),
    ("FBANEO.pak/default.cfg", 420),
    ("FBNEOCPS.pak/default.cfg", 420),
    ("FBNEOGEO.pak/default.cfg", 420),
    ("FC.pak/default.cfg", 420),
    ("GBA.pak/default.cfg", 420),
    ("GBC.pak/default.cfg", 420),
    ("MGBA.pak/default.cfg", 420),
    ("PKM.pak/default.cfg", 420),
    ("SGB.pak/default.cfg", 420),
]

CORE_FILES = [
    "chimerasnes_libretro.so",
    "fake08_libretro.so",
    "fbneo_libretro.so",
    "fceumm_libretro.so",
    "gambatte_libretro.so",
    "genesis_plus_gx_libretro.so",
    "gpsp_libretro.so",
    "km_mame2003_xtreme_amped_libretro.so",
    "km_morpheuscast_xtreme_libretro.so",
    "mednafen_pce_fast_libretro.so",
    "mednafen_vb_libretro.so",
    "mednafen_wswan_libretro.so",
    "mgba_libretro.so",
    "parallel_n64_libretro.so",
    "pcsx_rearmed_libretro.so",
    "picodrive_libretro.so",
    "ppsspp_libretro.so",
    "ppsspp_xtreme_libretro.so",
    "snes9x_libretro.so",
    "yabadabadoo_libretro.so",
]


def read_version() -> str:
    return (REPO_ROOT / "version.txt").read_text(encoding="utf-8").strip()


def read_payload_bytes(item: dict) -> bytes:
    raw = item["raw_bytes"] if "raw_bytes" in item else pathlib.Path(item["src"]).read_bytes()
    if item.get("text_lf"):
        raw = raw.replace(b"\r\n", b"\n")
    return raw


def md5_bytes(data: bytes) -> str:
    return hashlib.md5(data).hexdigest()


def _verify_vermagic(ko_path: pathlib.Path) -> None:
    if EXPECTED_VERMAGIC not in ko_path.read_bytes():
        raise ValueError(f"Module {ko_path.name} does not match expected kernel vermagic")


def _verify_arm32_elf(path: pathlib.Path) -> None:
    data = path.read_bytes()[:20]
    if data[:4] != b"\x7fELF" or data[4] != 1 or data[5] != 1 or data[18:20] != b"\x28\x00":
        raise ValueError(f"{path.name} is not a valid 32-bit little-endian ARM ELF")


def collect_artifacts(source_dir: pathlib.Path) -> list[dict]:
    uimage_path = source_dir / "src" / "kernel-rg35xx" / "uImage-rg35xx-extreme"
    uimage_sha = hashlib.sha256(uimage_path.read_bytes()).hexdigest()
    if uimage_sha != EXTREME_UIMAGE_SHA256:
        raise ValueError(f"uImage-rg35xx-extreme SHA-256 mismatch ({uimage_sha} != {EXTREME_UIMAGE_SHA256})")

    minarch_path = source_dir / "src" / "minarch" / "build" / "rg35xx" / "minarch.elf"
    minarch_md5 = md5_bytes(minarch_path.read_bytes())
    if minarch_md5 != MINARCH_EXPECTED_MD5:
        raise ValueError(f"minarch.elf MD5 mismatch ({minarch_md5} != {MINARCH_EXPECTED_MD5})")

    specs: list[dict] = [
        {"src": uimage_path, "p": "boot:/uImage", "n": "boot/uImage", "m": None, "u": None, "g": None, "text_lf": False},
        {"src": source_dir / "build" / "miaui-web-manager", "p": "/userdata/Profile/bin/miaui-web-manager", "n": "userdata/Profile/bin/miaui-web-manager", "m": 493, "u": 1000, "g": 100, "text_lf": False},
        {"src": source_dir / "src" / "libmsettings" / "libmsettings.so", "p": "/lib/libmsettings.so", "n": "rootfs/lib/libmsettings.so", "m": 493, "u": 0, "g": 0, "text_lf": False},
        {"src": source_dir / "src" / "minui" / "ringlog" / "ringlog.elf", "p": "/opt/minui/bin/ringlog.elf", "n": "rootfs/opt/minui/bin/ringlog.elf", "m": 493, "u": 0, "g": 0, "text_lf": False},
        {"src": source_dir / "skeleton" / "SYSTEM" / "opt" / "minui" / "bin" / "fe.sh", "p": "/opt/minui/bin/fe.sh", "n": "rootfs/opt/minui/bin/fe.sh", "m": 493, "u": 0, "g": 0, "text_lf": True},
        {"src": source_dir / "skeleton" / "SYSTEM" / "opt" / "minui" / "res" / "assets@2x.png", "p": "/opt/minui/res/assets@2x.png", "n": "rootfs/opt/minui/res/assets@2x.png", "m": 420, "u": 0, "g": 0, "text_lf": False},
        {"src": source_dir / "src" / "minui" / "build" / "rg35xx" / "minui.elf", "p": "/opt/minui/bin/minui.elf", "n": "rootfs/opt/minui/bin/minui.elf", "m": 493, "u": 0, "g": 0, "text_lf": False},
        {"src": minarch_path, "p": "/opt/minui/bin/minarch.elf", "n": "rootfs/opt/minui/bin/minarch.elf", "m": 493, "u": 0, "g": 0, "text_lf": False},
        {"src": source_dir / "skeleton" / "SYSTEM" / "opt" / "minui" / "bin" / "overclock.elf", "p": "/opt/minui/bin/overclock.elf", "n": "rootfs/opt/minui/bin/overclock.elf", "m": 493, "u": 0, "g": 0, "text_lf": True},
        {"src": source_dir / "skeleton" / "SYSTEM" / "usr" / "sbin" / "usbnet.sh", "p": "/usr/sbin/usbnet.sh", "n": "rootfs/usr/sbin/usbnet.sh", "m": 493, "u": 0, "g": 0, "text_lf": True},
        {"src": source_dir / "skeleton" / "SYSTEM" / "usr" / "sbin" / "wifinet.sh", "p": "/usr/sbin/wifinet.sh", "n": "rootfs/usr/sbin/wifinet.sh", "m": 493, "u": 0, "g": 0, "text_lf": True},
        {"src": source_dir / "skeleton" / "SYSTEM" / "usr" / "sbin" / "hdmi-ctl.sh", "p": "/usr/sbin/hdmi-ctl.sh", "n": "rootfs/usr/sbin/hdmi-ctl.sh", "m": 493, "u": 0, "g": 0, "text_lf": True},
        {"src": source_dir / "skeleton" / "SYSTEM" / "usr" / "bin" / "poweroff.sh", "p": "/usr/bin/poweroff.sh", "n": "rootfs/usr/bin/poweroff.sh", "m": 493, "u": 0, "g": 0, "text_lf": True},
        {"src": source_dir / "skeleton" / "SYSTEM" / "etc" / "sysctl.d" / "90-zram.conf", "p": "/etc/sysctl.d/90-zram.conf", "n": "rootfs/etc/sysctl.d/90-zram.conf", "m": 420, "u": 0, "g": 0, "text_lf": True},
        {"src": source_dir / "skeleton" / "SYSTEM" / "etc" / "init.d" / "S02clock", "p": "/etc/init.d/S02clock", "n": "rootfs/etc/init.d/S02clock", "m": 493, "u": 0, "g": 0, "text_lf": True},
        {"src": source_dir / "skeleton" / "SYSTEM" / "etc" / "init.d" / "S03performance", "p": "/etc/init.d/S03performance", "n": "rootfs/etc/init.d/S03performance", "m": 493, "u": 0, "g": 0, "text_lf": True},
        {"src": source_dir / "skeleton" / "SYSTEM" / "etc" / "init.d" / "D01swap", "p": "/etc/init.d/D01swap", "n": "rootfs/etc/init.d/D01swap", "m": 493, "u": 0, "g": 0, "text_lf": True},
        {"src": source_dir / "skeleton" / "SYSTEM" / "etc" / "init.d" / "S50overclock", "p": "/etc/init.d/S50overclock", "n": "rootfs/etc/init.d/S50overclock", "m": 493, "u": 0, "g": 0, "text_lf": True},
        {"src": source_dir / "skeleton" / "SYSTEM" / "sbin" / "hotplug", "p": "/sbin/hotplug", "n": "rootfs/sbin/hotplug", "m": 493, "u": 0, "g": 0, "text_lf": True},
        {"src": source_dir / "external" / "python" / "ra_fetch" / "ra_fetch.py", "p": "/userdata/Tools/RetroAchievements.pak/ra_fetch.py", "n": "userdata/Tools/RetroAchievements.pak/ra_fetch.py", "m": 493, "u": 1000, "g": 100, "text_lf": True},
        # Extreme kernel profile markers
        {"raw_bytes": b"", "p": "/userdata/Profile/extreme_irq_affinity", "n": "userdata/Profile/extreme_irq_affinity", "m": 420, "u": 1000, "g": 100, "text_lf": False},
        {"raw_bytes": b"extreme\n", "p": "/userdata/Profile/kernel_profile", "n": "userdata/Profile/kernel_profile", "m": 420, "u": 1000, "g": 100, "text_lf": False},
    ]

    # Kernel modules (Extreme 3.10.37)
    mod_dir = source_dir / "build" / "modules-extreme" / "3.10.37"
    for idx_name in ("modules.dep", "modules.alias"):
        specs.append({
            "src": mod_dir / idx_name,
            "p": f"/lib/modules/3.10.37/{idx_name}",
            "n": f"rootfs/lib/modules/3.10.37/{idx_name}",
            "m": 420, "u": 0, "g": 0, "text_lf": True,
        })
    for ko in sorted((mod_dir / "usb").glob("*.ko")):
        _verify_vermagic(ko)
        specs.append({
            "src": ko,
            "p": f"/lib/modules/3.10.37/usb/{ko.name}",
            "n": f"rootfs/lib/modules/3.10.37/usb/{ko.name}",
            "m": 420, "u": 0, "g": 0, "text_lf": False,
        })
    for ko in sorted(mod_dir.glob("*.ko")):
        _verify_vermagic(ko)
        specs.append({
            "src": ko,
            "p": f"/userdata/Profile/modules/3.10.37/{ko.name}",
            "n": f"userdata/Profile/modules/3.10.37/{ko.name}",
            "m": 420, "u": 1000, "g": 100, "text_lf": False,
        })

    # All 20 Libretro cores (including experimental ppsspp_xtreme_libretro.so)
    cores_dir = source_dir / "build" / "cores"
    for core_name in CORE_FILES:
        cp = cores_dir / core_name
        if not cp.is_file():
            raise FileNotFoundError(f"Missing core binary: {cp}")
        _verify_arm32_elf(cp)
        specs.append({
            "src": cp,
            "p": f"/userdata/Cores/{core_name}",
            "n": f"userdata/Cores/{core_name}",
            "m": 493, "u": 1000, "g": 100, "text_lf": False,
        })

    # All 10 GLSL shaders (keep existing user edits)
    for sh in sorted((source_dir / "skeleton" / "ROMS" / "Shaders").glob("*.glsl")):
        specs.append({
            "src": sh,
            "p": f"/userdata/Shaders/{sh.name}",
            "n": f"userdata/Shaders/{sh.name}",
            "m": 420, "u": 1000, "g": 100, "text_lf": True, "k": True,
        })

    # Shared overlays (keep existing user edits)
    for png in sorted((source_dir / "skeleton" / "ROMS" / "Overlays").glob("*.png")):
        specs.append({
            "src": png,
            "p": f"/userdata/Overlays/{png.name}",
            "n": f"userdata/Overlays/{png.name}",
            "m": 420, "u": 1000, "g": 100, "text_lf": False, "k": True,
        })

    # Per-system overlays (keep existing user edits)
    emus_dir = source_dir / "skeleton" / "ROMS" / "Emus"
    for png in sorted(emus_dir.glob("*.pak/overlays/*.png")):
        pak_name = png.parent.parent.name
        specs.append({
            "src": png,
            "p": f"/userdata/Emus/{pak_name}/overlays/{png.name}",
            "n": f"userdata/Emus/{pak_name}/overlays/{png.name}",
            "m": 420, "u": 1000, "g": 100, "text_lf": False, "k": True,
        })

    # Emulator launchers & configs (including SS.pak, FLY.pak, N64.pak, PSP.pak, PS.pak)
    for rel_emu, mode in EMU_CFG_SPECS:
        specs.append({
            "src": emus_dir / rel_emu,
            "p": f"/userdata/Emus/{rel_emu}",
            "n": f"userdata/Emus/{rel_emu}",
            "m": mode, "u": 1000, "g": 100, "text_lf": True,
        })

    for item in specs:
        if "raw_bytes" not in item and not item["src"].is_file():
            raise FileNotFoundError(f"Missing build artifact: {item['src']}")
    return specs


def build_plan(artifacts: list[dict], version: str, created: str | None = None) -> dict:
    created_ts = created or datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
    file_entries = []
    for item in artifacts:
        raw = read_payload_bytes(item)
        entry = {"p": item["p"], "n": item["n"], "s": len(raw), "h": md5_bytes(raw)}
        if item.get("m") is not None:
            entry["m"] = item["m"]
            entry["u"] = item["u"]
            entry["g"] = item["g"]
        if item.get("k"):
            entry["k"] = True
        file_entries.append(entry)

    return {
        "schema": "miaui-update-plan/1",
        "version": f"extended-extreme-v{version}",
        "from": ["3.0.0", "3.0.1", "3.0.2"],
        "created": created_ts,
        "image": f"MiaUI Extended Extreme v{version}",
        "boot": True,
        "rootfs": True,
        "bytes": sum(f["s"] for f in file_entries),
        "files": file_entries,
        "dirs": [
            {"p": "/etc/sysctl.d", "m": 493, "u": 0, "g": 0},
            {"p": "/lib/modules/3.10.37", "m": 493, "u": 0, "g": 0},
            {"p": "/lib/modules/3.10.37/usb", "m": 493, "u": 0, "g": 0},
            {"p": "/userdata/Cores", "m": 511, "u": 1000, "g": 100},
            {"p": "/userdata/Emus/SS.pak", "m": 511, "u": 1000, "g": 100},
            {"p": "/userdata/Bios/SS", "m": 511, "u": 1000, "g": 100},
            {"p": "/userdata/Bios/PSP", "m": 511, "u": 1000, "g": 100},
            {"p": "/userdata/Roms/Sega Saturn (SS)", "m": 511, "u": 1000, "g": 100},
            {"p": "/userdata/Profile/bin", "m": 511, "u": 1000, "g": 100},
            {"p": "/userdata/Profile/modules", "m": 511, "u": 1000, "g": 100},
            {"p": "/userdata/Profile/modules/3.10.37", "m": 511, "u": 1000, "g": 100},
            {"p": "/userdata/Cheats", "m": 511, "u": 1000, "g": 100},
            {"p": "/userdata/Shaders", "m": 511, "u": 1000, "g": 100},
            {"p": "/userdata/Overlays", "m": 511, "u": 1000, "g": 100},
        ],
        "links": [
            {"p": "/usr/sbin/miaui-web-manager", "l": "/userdata/Profile/bin/miaui-web-manager", "u": 0, "g": 0}
        ],
        "meta": [],
        "delete": [
            "/userdata/Profile/debug_log_enable",
        ],
        "rmdir": [],
        "moves": [],
    }


def _add_bytes_to_tar(tf: tarfile.TarFile, arc_name: str, data: bytes, mode: int = 0o644, uid: int = 0, gid: int = 0) -> None:
    ti = tarfile.TarInfo(name=arc_name)
    ti.size = len(data)
    ti.mode = mode
    ti.uid = uid
    ti.gid = gid
    ti.uname = "root"
    ti.gname = "root"
    ti.mtime = DETERMINISTIC_MTIME
    tf.addfile(ti, io.BytesIO(data))


def write_update_tar_gz(out_dir: pathlib.Path, plan: dict, staged_files: list[dict]) -> tuple[pathlib.Path, str]:
    out_dir.mkdir(parents=True, exist_ok=True)
    for stale in out_dir.glob("update_*.tar.gz"):
        stale.unlink()

    buf = io.BytesIO()
    with gzip.GzipFile(fileobj=buf, mode="wb", mtime=0) as gz:
        with tarfile.open(fileobj=gz, mode="w", format=tarfile.PAX_FORMAT) as tf:
            plan_bytes = (json.dumps(plan, indent=1) + "\n").encode("utf-8")
            _add_bytes_to_tar(tf, "plan.json", plan_bytes, mode=0o644)
            for item in staged_files:
                raw = read_payload_bytes(item)
                mode = item["m"] if item.get("m") is not None else 0o644
                uid = item["u"] if item.get("u") is not None else 0
                gid = item["g"] if item.get("g") is not None else 0
                _add_bytes_to_tar(tf, item["n"], raw, mode=mode, uid=uid, gid=gid)

    tar_bytes = buf.getvalue()
    crc_hex = f"{zlib.crc32(tar_bytes) & 0xFFFFFFFF:08x}"
    tar_path = out_dir / f"update_{crc_hex}.tar.gz"
    tar_path.write_bytes(tar_bytes)
    return tar_path, crc_hex


def _write_zip_entry(zf: zipfile.ZipFile, arc_name: str, data: bytes, mode: int) -> None:
    zi = zipfile.ZipInfo(arc_name, date_time=(2026, 12, 28, 0, 0, 0))
    zi.create_system = 3
    zi.compress_type = zipfile.ZIP_DEFLATED
    zi.external_attr = ((stat.S_IFREG | mode) & 0xFFFF) << 16
    zf.writestr(zi, data)


def build_pack_zip(out_zip: pathlib.Path, launch_sh: pathlib.Path, local_updater: pathlib.Path, tar_gz: pathlib.Path) -> None:
    out_zip.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out_zip, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        _write_zip_entry(zf, "Updater.pak/launch.sh", launch_sh.read_bytes().replace(b"\r\n", b"\n"), 0o755)
        _write_zip_entry(zf, "Updater.pak/local_updater.py", local_updater.read_bytes().replace(b"\r\n", b"\n"), 0o755)
        _write_zip_entry(zf, f"Updater.pak/{tar_gz.name}", tar_gz.read_bytes(), 0o644)


def _is_excluded_source(rel: str) -> bool:
    if not rel:
        return True
    low = rel.lower()
    if any(tok in low for tok in ("romstore", "build_love", "docs/superpowers/", "docs/designs/", "hash.txt", "uimage")):
        return True
    if rel.endswith((".o", ".elf", ".ko", ".so", ".png", "miaui-web-manager")) or "/build/" in f"/{rel}":
        return True
    return False


def _sanitize_source_bytes(raw: bytes) -> bytes:
    raw = re.sub(rb"From: Antigravity <[^>]+>", b"From: v3n0m3n0 <v3n0m3n0@users.noreply.github.com>", raw)
    raw = re.sub(rb"From: kernel-rg35xx <claude@anthropic\.com>", b"From: kernel-rg35xx <build@localhost>", raw)
    raw = re.sub(rb"Kamil\s+Brokowski", b"v3n0m3n0", raw, flags=re.IGNORECASE)
    raw = re.sub(rb"Users[/\\]KB", b"home/builder", raw, flags=re.IGNORECASE)
    return raw


def build_source_archive(rg35xx_dir: pathlib.Path, out_tar_gz: pathlib.Path, version: str) -> None:
    out_tar_gz.parent.mkdir(parents=True, exist_ok=True)
    # Include both committed changes vs origin/main and current working-tree modifications/new patches
    diff_committed = subprocess.check_output(
        [
            "git", "-C", str(rg35xx_dir), "diff", "origin/main..HEAD", "--",
            "external/python/ra_fetch", "skeleton", "src", "tests", "tools",
            ":(exclude)src/romstore", ":(exclude)tests/romstore",
            ":(exclude)tools/build_love_armv7.ps1", ":(exclude)tools/build_romstore_pak.ps1",
            ":(exclude)*.so", ":(exclude)*.elf", ":(exclude)*.png",
        ]
    )
    diff_wt = subprocess.check_output(
        [
            "git", "-C", str(rg35xx_dir), "diff", "HEAD", "--",
            "external/python/ra_fetch", "skeleton", "src", "tests", "tools",
            ":(exclude)src/romstore", ":(exclude)tests/romstore",
            ":(exclude)tools/build_love_armv7.ps1", ":(exclude)tools/build_romstore_pak.ps1",
            ":(exclude)*.so", ":(exclude)*.elf", ":(exclude)*.png",
        ]
    )
    tracked_changed = subprocess.check_output(
        [
            "git", "-C", str(rg35xx_dir), "diff", "--name-only", "--diff-filter=ACMRT", "origin/main", "--",
            "external/python/ra_fetch", "skeleton", "src", "tests", "tools",
        ],
        text=True,
    ).splitlines()
    untracked = subprocess.check_output(
        [
            "git", "-C", str(rg35xx_dir), "ls-files", "--others", "--exclude-standard", "--",
            "external/python/ra_fetch", "skeleton", "src", "tests", "tools",
        ],
        text=True,
    ).splitlines()

    buf = io.BytesIO()
    with gzip.GzipFile(fileobj=buf, mode="wb", mtime=0) as gz:
        with tarfile.open(fileobj=gz, mode="w", format=tarfile.PAX_FORMAT) as tf:
            _add_bytes_to_tar(tf, f"miaui-extended-extreme-v{version}-base.patch", _sanitize_source_bytes(diff_committed), mode=0o644)
            _add_bytes_to_tar(tf, f"miaui-extended-extreme-v{version}-updates.patch", _sanitize_source_bytes(diff_wt), mode=0o644)
            for rel in sorted(set(tracked_changed) | set(untracked)):
                if _is_excluded_source(rel):
                    continue
                src_file = rg35xx_dir / rel
                if not src_file.is_file():
                    continue
                raw = src_file.read_bytes()
                if rel.endswith((".patch", ".sh", ".py", ".c", ".h", ".go", ".js", ".mjs", ".css", ".html", ".md", ".cfg", ".conf", ".ps1", ".glsl")) or rel.startswith("skeleton/SYSTEM/etc/init.d/"):
                    raw = _sanitize_source_bytes(raw)
                if rel.endswith((".sh", ".py")) or rel.startswith("skeleton/SYSTEM/etc/init.d/"):
                    raw = raw.replace(b"\r\n", b"\n")
                mode = 0o755 if (rel.endswith((".sh", ".ps1", ".py")) or rel.startswith("skeleton/SYSTEM/etc/init.d/")) else 0o644
                _add_bytes_to_tar(tf, rel, raw, mode=mode)

    out_tar_gz.write_bytes(buf.getvalue())


def write_sha256sums(release_dir: pathlib.Path) -> pathlib.Path:
    files_to_hash = sorted(
        f for f in release_dir.iterdir() if f.is_file() and f.name != "SHA256SUMS.txt"
    )
    lines = [f"{hashlib.sha256(f.read_bytes()).hexdigest()}  {f.name}" for f in files_to_hash]
    sums_path = release_dir / "SHA256SUMS.txt"
    sums_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return sums_path


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Build MiaUI Extended Extreme release artifacts.")
    parser.add_argument("--source-dir", type=pathlib.Path, default=DEFAULT_SOURCE_DIR)
    args = parser.parse_args(argv)

    ver = read_version()
    src_dir = args.source_dir.resolve()
    release_dir = REPO_ROOT / "release"
    release_dir.mkdir(parents=True, exist_ok=True)
    for stale in list(release_dir.glob("*.zip")) + list(release_dir.glob("*.tar.gz")):
        stale.unlink()

    artifacts = collect_artifacts(src_dir)
    plan = build_plan(artifacts, ver)

    with tempfile.TemporaryDirectory() as tmp:
        tar_path, crc_hex = write_update_tar_gz(pathlib.Path(tmp), plan, artifacts)
        zip_path = release_dir / f"MiaUI-Extended-Extreme_v{ver}.zip"
        build_pack_zip(zip_path, REPO_ROOT / "updater" / "launch.sh", REPO_ROOT / "updater" / "local_updater.py", tar_path)

    src_tar_path = release_dir / f"MiaUI-Extended-Extreme-src_v{ver}.tar.gz"
    build_source_archive(src_dir, src_tar_path, ver)
    sums_path = write_sha256sums(release_dir)

    print(f"[OK] Built {zip_path.name} ({zip_path.stat().st_size} B, {len(artifacts)} files, payload CRC32={crc_hex})")
    print(f"[OK] Built {src_tar_path.name} ({src_tar_path.stat().st_size} B)")
    print(f"[OK] Wrote {sums_path.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
