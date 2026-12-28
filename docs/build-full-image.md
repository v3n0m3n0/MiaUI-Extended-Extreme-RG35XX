# Build Your Own Ready-to-Flash SD Image

If you ever want to build your own `.img.gz` from an official MiaUI `v3.0.0–v3.0.2` base image and a `MiaUI-Extended-Extreme_v*.zip` update pack, use the included **`tools/build_full_image.py`** script.

## Requirements
- **Linux** (or **Docker Desktop** on Windows/macOS with a privileged container)
- `python3`, `losetup`, `mount`, `umount`, `tar`, and `gzip`
- Root privileges (needed only to loop-mount the image partitions)
- An official base image (for example `miau_rg35xx_v3.0.2-PUBLIC-RELEASE-*.img.gz`)
- `MiaUI-Extended-Extreme_v1.0.0.zip`

## Command (Linux)

```bash
sudo python3 tools/build_full_image.py \
  --base-image path/to/miaui_v3.0.2_base.img.gz \
  --pack-zip release/MiaUI-Extended-Extreme_v1.0.0.zip \
  --output release/MiaUI-Extended-Extreme_v1.0.0.img.gz
```

## What the Script Does
1. Decompresses the base image into a temporary working copy (your original base file is never modified).
2. Attaches its partitions (`boot`, `rootfs`, and `userdata`).
3. Applies every file, directory, symlink, and cleanup rule from `plan.json` — including the Extreme KERNEL, all 20 cores, shaders, overlays, emulator settings, and disabling `Debug Log`.
4. Flushes writes, cleanly unmounts all partitions, and compresses the finished image with `gzip`.
5. Prints the final file size and **SHA-256** checksum so you can verify it before flashing.

## Flashing the Result
Flash the generated `.img.gz` to your microSD card with **BalenaEtcher**, **Rufus**, or **Raspberry Pi Imager** — exactly like the original MiaUI image.
