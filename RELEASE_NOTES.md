# MiaUI Extended Extreme `v1.0.0`

First public release of **MiaUI Extended Extreme** for the **Anbernic RG35XX (OG / 2023)**, built on [**MiaUI v3.0.0**](https://github.com/miaui-cfw/MiaUI-GPU-RG35XX) (with selected `v3.0.2` fixes and improvements).

## Downloads
- **`MiaUI-Extended-Extreme_v1.0.0.img.gz`** — Ready-to-flash full SD card image (BalenaEtcher / Rufus / Raspberry Pi Imager).
- **`MiaUI-Extended-Extreme_v1.0.0.zip`** — All-in-one `Updater.pak` upgrade for existing MiaUI `v3.0.0–v3.0.2` installations (preserves ROMs, saves, BIOS, and custom shaders/overlays).
- **`MiaUI-Extended-Extreme-src_v1.0.0.tar.gz`** — Anonymized GPL source code, kernel config, and patches.
- **`SHA256SUMS.txt`** — Checksums for all release files.

## Highlights
- **Extreme KERNEL** with mono audio speed fix, HDMI mirroring, exFAT SD2 support, faster gamepad polling, optional `128 MB` ZRAM, and **38 USB & Wi-Fi drivers** (`31` USB + `7` Wi-Fi).
- **20 preinstalled emulator cores**, including **Sega Saturn** (`Yabadabadoo`), **PSP** (`PPSSPP v2.0` + experimental `PPSSPP Xtreme`), **Nintendo 64** (`Glide64`), **Dreamcast** (`MorpheusCast Xtreme`), **PlayStation** (`PCSX-ReARMed`), **Arcade** (`FBNeo`, `MAME 2003 Xtreme Amped`), and 12 handheld/2D cores.
- **Browser Web Manager (Port `80`)** with File Manager, 48-system BIOS Manager, Box Art & Descriptions Scraper, Cheats Hub, and USB Wi-Fi setup.
- **10 GLSL shaders** (press `Y` in-game to switch live) and curated `640×480` overlays.
- **Stability-first defaults (`1488 MHz / 400 MHz`)** on all heavy cores, with optional per-game CPU/GPU overclocking unlocked right in the menu.
- **Save-state crash hotfix** (fixes background save crash when writing save states, SRAM, or thumbnails), **Delete Save** from the menu, **Undo Load**, and **16 MB Rewind** for 8-bit & 16-bit games.
- **Extra QoL features:** **Game Info & Playtime (`Y`)**, **Quick Game Switcher (`START`)**, **Menu Haptics**, **Timezone selector**, **Audio Quality (`Linear`/`Cubic`)**, **Audio Latency (`Normal`/`Low`)**, and **`MiaUI Extended Extreme`** shown in **Settings → About**.
- **Debug Log disabled by default** for cleaner performance and longer SD card life.

## Important Notes
- **No ROMs or BIOS files** are included — add your own legal files after flashing.
- `ppsspp_xtreme_libretro.so` is included as an **experimental** extra PSP core.
- Full guides for every feature are in the [`docs/`](https://github.com/v3n0m3n0/MiaUI-Extended-Extreme-RG35XX/tree/main/docs) folder.
