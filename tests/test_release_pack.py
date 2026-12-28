import hashlib
import json
import pathlib
import tarfile
import unittest
import zipfile

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
RELEASE_DIR = REPO_ROOT / "release"
VER = (REPO_ROOT / "version.txt").read_text(encoding="utf-8").strip()

FORBIDDEN_TERMS = [
    b"kamil",
    b"brokowski",
    b"users/kb",
    b"users\\kb",
    b"kb@",
    b"antigravity",
    b"claude",
    b"anthropic",
    b"romstore",
]

EXPECTED_CORES = {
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
}

EXPECTED_MINARCH_MD5 = "8cdf13349a485835f711f524080a382e"


class TestMiaUIExtendedExtremeRelease(unittest.TestCase):
    def test_release_assets_and_sha256sums(self):
        zip_path = RELEASE_DIR / f"MiaUI-Extended-Extreme_v{VER}.zip"
        src_path = RELEASE_DIR / f"MiaUI-Extended-Extreme-src_v{VER}.tar.gz"
        img_path = RELEASE_DIR / f"MiaUI-Extended-Extreme_v{VER}.img.gz"
        sums_path = RELEASE_DIR / "SHA256SUMS.txt"

        for p in (zip_path, src_path, img_path, sums_path):
            self.assertTrue(p.is_file(), f"Missing release asset: {p}")
            self.assertGreater(p.stat().st_size, 0, f"Empty release asset: {p}")

        parsed = {}
        for line in sums_path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                digest, name = line.split("  ", 1)
                parsed[name] = digest

        for p in (zip_path, src_path, img_path):
            actual = hashlib.sha256(p.read_bytes()).hexdigest()
            self.assertEqual(parsed.get(p.name), actual, f"SHA-256 mismatch for {p.name}")

    def test_zip_manifest_cores_hotfix_and_debug_log_off(self):
        zip_path = RELEASE_DIR / f"MiaUI-Extended-Extreme_v{VER}.zip"
        with zipfile.ZipFile(zip_path, "r") as zf:
            names = set(zf.namelist())
            self.assertIn("Updater.pak/launch.sh", names)
            self.assertIn("Updater.pak/local_updater.py", names)
            tars = [n for n in names if n.startswith("Updater.pak/update_") and n.endswith(".tar.gz")]
            self.assertEqual(len(tars), 1)
            tar_bytes = zf.read(tars[0])

        import io
        with tarfile.open(fileobj=io.BytesIO(tar_bytes), mode="r:gz") as tf:
            plan = json.loads(tf.extractfile("plan.json").read().decode("utf-8"))
            self.assertEqual(plan["schema"], "miaui-update-plan/1")
            self.assertIn("/userdata/Profile/debug_log_enable", plan["delete"])
            self.assertIn("3.0.0", plan["from"])
            self.assertIn("3.0.2", plan["from"])

            files_by_dest = {f["p"]: f for f in plan["files"]}
            # All 20 cores
            present_cores = {p.rsplit("/", 1)[-1] for p in files_by_dest if p.startswith("/userdata/Cores/")}
            self.assertEqual(present_cores, EXPECTED_CORES)
            # Wave 10 minarch hotfix MD5
            self.assertEqual(files_by_dest["/opt/minui/bin/minarch.elf"]["h"], EXPECTED_MINARCH_MD5)
            # Extreme kernel markers
            self.assertIn("/userdata/Profile/extreme_irq_affinity", files_by_dest)
            self.assertIn("/userdata/Profile/kernel_profile", files_by_dest)
            # 10 shaders with keep-existing flag
            shaders = [f for p, f in files_by_dest.items() if p.startswith("/userdata/Shaders/") and p.endswith(".glsl")]
            self.assertEqual(len(shaders), 10)
            self.assertTrue(all(f.get("k") is True for f in shaders))
            # No RomStore in manifest
            for p in files_by_dest:
                self.assertNotIn("romstore", p.lower())

    def test_docs_and_repo_privacy_and_no_romstore(self):
        scan_targets = [
            REPO_ROOT / "README.md",
            REPO_ROOT / "NOTICE",
            REPO_ROOT / "RELEASE_NOTES.md",
        ]
        scan_targets.extend(sorted((REPO_ROOT / "docs").rglob("*.md")))
        scan_targets.extend(sorted((REPO_ROOT / "tools").glob("*.py")))

        for path in scan_targets:
            low = path.read_bytes().lower()
            for term in FORBIDDEN_TERMS:
                if path.name == "build_release.py" and term == b"romstore":
                    continue
                if path.name == "build_release.py" and term in (b"kamil", b"brokowski", b"users/kb", b"users\\kb", b"antigravity", b"claude", b"anthropic"):
                    continue
                self.assertNotIn(term, low, f"Forbidden term {term!r} found in {path}")

    def test_source_archive_sanitized(self):
        src_path = RELEASE_DIR / f"MiaUI-Extended-Extreme-src_v{VER}.tar.gz"
        with tarfile.open(src_path, mode="r:gz") as tf:
            for member in tf.getmembers():
                self.assertNotIn("romstore", member.name.lower(), f"RomStore leaked in src tarball: {member.name}")
                self.assertFalse(member.name.endswith(".so"), f".so leaked in src tarball: {member.name}")
                if member.isfile() and member.size < 2 * 1024 * 1024:
                    raw = tf.extractfile(member).read().lower()
                    for term in (b"kamil brokowski", b"users/kb", b"users\\kb", b"antigravity", b"claude@anthropic"):
                        self.assertNotIn(term, raw, f"Private term {term!r} leaked in {member.name}")


if __name__ == "__main__":
    unittest.main()
