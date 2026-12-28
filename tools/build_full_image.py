#!/usr/bin/env python3
"""Builds a ready-to-flash MiaUI Extended Extreme SD card image (.img.gz).

Takes an official MiaUI v3.0.x base image (.img or .img.gz) and the all-in-one
MiaUI-Extended-Extreme_v<ver>.zip Updater.pak package, applies every file,
directory, symlink, deletion, and boot:/uImage directly to the image partitions
(using loop mounts on Linux), cleans temporary files, and compresses the result
with gzip so users can flash it with BalenaEtcher, Rufus, or Raspberry Pi Imager.

Must be run on Linux (or inside a privileged Docker container) with root
privileges, losetup, mount, tar, gzip, and python3 available.
"""
import argparse
import gzip
import hashlib
import json
import os
import pathlib
import shutil
import struct
import subprocess
import sys
import tempfile
import zipfile


def parse_mbr_partitions(img_path: pathlib.Path) -> list[tuple[int, int, int]]:
    """Return list of (ptype, offset_bytes, size_bytes) for non-empty MBR partitions."""
    with open(img_path, "rb") as f:
        mbr = f.read(512)
    if len(mbr) < 512 or mbr[510:512] != b"\x55\xaa":
        raise RuntimeError(f"Invalid MBR signature in {img_path}")
    parts = []
    for i in range(4):
        off = 446 + i * 16
        _, _, ptype, _, lba_start, n_sec = struct.unpack("<B3sB3sII", mbr[off : off + 16])
        if ptype != 0 and n_sec > 0:
            parts.append((ptype, lba_start * 512, n_sec * 512))
    return parts


def run(cmd: list[str], **kwargs) -> None:
    print("+", " ".join(str(c) for c in cmd), flush=True)
    subprocess.run(cmd, check=True, **kwargs)


def extract_base_image(base_path: pathlib.Path, out_img: pathlib.Path) -> None:
    if base_path.suffix == ".gz":
        print(f"Decompressing {base_path} -> {out_img} ...", flush=True)
        with gzip.open(base_path, "rb") as src, open(out_img, "wb") as dst:
            shutil.copyfileobj(src, dst, length=8 * 1024 * 1024)
    elif base_path.suffix == ".img":
        print(f"Copying {base_path} -> {out_img} ...", flush=True)
        shutil.copyfile(base_path, out_img)
    else:
        raise ValueError(f"Unsupported base image format: {base_path} (expected .img or .img.gz)")


def apply_plan_to_mounts(
    plan: dict,
    payload_dir: pathlib.Path,
    boot_mnt: pathlib.Path,
    rootfs_mnt: pathlib.Path,
    userdata_mnt: pathlib.Path | None,
) -> None:
    def resolve_target(dest: str) -> pathlib.Path:
        if dest.startswith("boot:/"):
            return boot_mnt / dest[len("boot:/"):]
        if dest.startswith("/userdata/") and userdata_mnt is not None:
            return userdata_mnt / dest[len("/userdata/"):]
        if dest.startswith("/"):
            return rootfs_mnt / dest.lstrip("/")
        raise ValueError(f"Unexpected destination path: {dest}")

    # 1. Create required directories
    for d in plan.get("dirs", []):
        target = resolve_target(d["p"])
        target.mkdir(parents=True, exist_ok=True)
        if d.get("m") is not None:
            os.chmod(target, d["m"])
        if d.get("u") is not None and d.get("g") is not None:
            os.chown(target, d["u"], d["g"])

    # 2. Copy payload files
    copied = 0
    for f in plan.get("files", []):
        src = payload_dir / f["n"]
        target = resolve_target(f["p"])
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, target)
        if not f["p"].startswith("boot:/"):
            if f.get("m") is not None:
                os.chmod(target, f["m"])
            if f.get("u") is not None and f.get("g") is not None:
                os.chown(target, f["u"], f["g"])
        copied += 1

    # 3. Create symlinks
    for ln in plan.get("links", []):
        target = resolve_target(ln["p"])
        target.parent.mkdir(parents=True, exist_ok=True)
        if target.exists() or target.is_symlink():
            target.unlink()
        os.symlink(ln["l"], target)

    # 4. Delete deprecated files (e.g. /userdata/Profile/debug_log_enable)
    for dpath in plan.get("delete", []):
        target = resolve_target(dpath)
        if target.exists() or target.is_symlink():
            target.unlink()

    print(f"[OK] Applied {copied} files, {len(plan.get('dirs', []))} dirs, {len(plan.get('links', []))} links, {len(plan.get('delete', []))} deletions.")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Build a ready-to-flash MiaUI Extended Extreme .img.gz.")
    parser.add_argument("--base-image", type=pathlib.Path, required=True, help="Official MiaUI v3.0.x .img or .img.gz")
    parser.add_argument("--pack-zip", type=pathlib.Path, required=True, help="MiaUI-Extended-Extreme_v<ver>.zip")
    parser.add_argument("--output", type=pathlib.Path, required=True, help="Output .img.gz path")
    args = parser.parse_args(argv)

    if os.name != "posix" or os.geteuid() != 0:
        print("ERROR: build_full_image.py must run as root on Linux (or inside a privileged Docker container).", file=sys.stderr)
        return 1

    with tempfile.TemporaryDirectory(prefix="miaui_img_") as tmp_str:
        tmp = pathlib.Path(tmp_str)
        work_img = tmp / "work.img"
        extract_base_image(args.base_image.resolve(), work_img)

        payload_dir = tmp / "payload"
        payload_dir.mkdir()
        with zipfile.ZipFile(args.pack_zip.resolve(), "r") as zf:
            tar_names = [n for n in zf.namelist() if n.endswith(".tar.gz") and n.startswith("Updater.pak/update_")]
            if len(tar_names) != 1:
                raise RuntimeError(f"Expected 1 update tarball in zip, found: {tar_names}")
            tar_path = tmp / "update.tar.gz"
            tar_path.write_bytes(zf.read(tar_names[0]))
        run(["tar", "-xzf", str(tar_path), "-C", str(payload_dir)])
        plan = json.loads((payload_dir / "plan.json").read_text(encoding="utf-8"))

        # Parse MBR offsets directly and mount with loop,offset=...,sizelimit=...
        parts = parse_mbr_partitions(work_img)
        if len(parts) < 2:
            raise RuntimeError(f"Expected at least 2 MBR partitions, found: {len(parts)}")
        for idx, (pt, off, sz) in enumerate(parts, 1):
            print(f"Partition {idx}: type=0x{pt:02x} offset={off} size={sz // (1024 * 1024)} MB", flush=True)

        boot_mnt = tmp / "mnt_boot"
        rootfs_mnt = tmp / "mnt_rootfs"
        userdata_mnt = tmp / "mnt_userdata"
        boot_mnt.mkdir()
        rootfs_mnt.mkdir()
        userdata_mnt.mkdir()

        mounted: list[pathlib.Path] = []
        try:
            _, b_off, b_sz = parts[0]
            run(["mount", "-o", f"loop,offset={b_off},sizelimit={b_sz}", str(work_img), str(boot_mnt)])
            mounted.append(boot_mnt)

            _, r_off, r_sz = parts[1]
            run(["mount", "-o", f"loop,offset={r_off},sizelimit={r_sz}", str(work_img), str(rootfs_mnt)])
            mounted.append(rootfs_mnt)

            ud_mnt = None
            if len(parts) >= 3:
                _, u_off, u_sz = parts[2]
                run(["mount", "-o", f"loop,offset={u_off},sizelimit={u_sz}", str(work_img), str(userdata_mnt)])
                mounted.append(userdata_mnt)
                ud_mnt = userdata_mnt

            apply_plan_to_mounts(plan, payload_dir, boot_mnt, rootfs_mnt, ud_mnt)
            run(["sync"])
        finally:
            for m in reversed(mounted):
                subprocess.run(["umount", str(m)], check=False)

        args.output.parent.mkdir(parents=True, exist_ok=True)
        print(f"Compressing final image -> {args.output} ...", flush=True)
        with open(work_img, "rb") as src, gzip.open(args.output, "wb", compresslevel=6) as dst:
            shutil.copyfileobj(src, dst, length=8 * 1024 * 1024)

    sha = hashlib.sha256(args.output.read_bytes()).hexdigest()
    print(f"[OK] Built {args.output} ({args.output.stat().st_size} B, SHA-256: {sha})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
