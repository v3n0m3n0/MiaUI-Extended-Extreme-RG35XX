# MiaUI Extended Extreme

[![Version: v1.0.0](https://img.shields.io/badge/Release-v1.0.0-blue.svg)](https://github.com/v3n0m3n0/MiaUI-Extended-Extreme-RG35XX/releases/tag/v1.0.0)
[![Device: Anbernic RG35XX](https://img.shields.io/badge/Device-Anbernic%20RG35XX%20(OG%20%2F%202023)-black.svg)](https://github.com/miaui-cfw/MiaUI-GPU-RG35XX)
[![Base: MiaUI v3.0.0 / v3.0.2](https://img.shields.io/badge/Base-MiaUI%20v3.0.0%20%2F%20v3.0.2-orange.svg)](https://github.com/miaui-cfw/MiaUI-GPU-RG35XX)
[![License: GPL-3.0](https://img.shields.io/badge/License-GPL--3.0-green.svg)](LICENSE)
[![Debug Log: OFF by default](https://img.shields.io/badge/Debug%20Log-OFF%20by%20default-brightgreen.svg)](docs/saves-cheats-and-stability.md)

**MiaUI Extended Extreme** is a complete, ready-to-play custom firmware package for the **Anbernic RG35XX (OG / 2023)**, built on top of [**MiaUI v3.0.0**](https://github.com/miaui-cfw/MiaUI-GPU-RG35XX) (with official `v3.0.2` fixes and improvements credited to the original author).

It ships in **two convenient formats** from the same release:
1. **Ready-to-Flash SD Card Image** (`MiaUI-Extended-Extreme_v1.0.0.img.gz`) — flash directly to a microSD card using BalenaEtcher, Rufus, or Raspberry Pi Imager, just like the original MiaUI image.
2. **All-in-One Update Pack** (`MiaUI-Extended-Extreme_v1.0.0.zip`) — upgrade an existing MiaUI `v3.0.0–v3.0.2` card without touching your ROMs, saves, or BIOS files.

---

## Why MiaUI Extended Extreme? (Compared to Base MiaUI `v3.0.0`)

| Area | Base MiaUI `v3.0.0` | **MiaUI Extended Extreme (`v1.0.0`)** |
| :--- | :--- | :--- |
| **System Kernel** | Standard kernel | **Extreme KERNEL** with mono audio speed fix, exFAT SD2 support, faster `100 Hz` gamepad polling, HDMI mirroring, optional ZRAM (`128 MB`), and **38 USB/Wi-Fi drivers** (`31` USB + `7` Wi-Fi) |
| **Playable Systems** | Base core selection | **20 preinstalled & tuned cores** — **Sega Saturn** (`Yabadabadoo`), **PSP** (`PPSSPP v2.0` + experimental `PPSSPP Xtreme`), **Nintendo 64** (`Glide64`), **Dreamcast** (`MorpheusCast Xtreme`), **PlayStation** (`PCSX-ReARMed`), **Arcade** (`FBNeo`, `MAME 2003 Xtreme Amped`), and 12 handheld/2D cores |
| **In-Game Shaders & Overlays** | Basic scaling | **Press `Y` in-game** to switch between **10 curated GLSL shaders** live (CRT, LCD, dot matrix, sharp scaling) with adjustable parameters + **curated `640×480` overlays** (live preview & global toggle) |
| **Web Manager (Browser)** | Basic access | Full browser dashboard on port `80`: **File Manager**, **48-system BIOS Manager**, **Box Art & Descriptions Scraper**, **Cheats Hub**, and **USB Wi-Fi Setup** |
| **Game Info & Playtime** | Not available | **Press `Y` in the game list** to view cover art, full game description, and total **playtime** |
| **Quick Game Switcher (`START`)** | Not available | Press **`START`** in the menu to jump straight into a quick switcher of recently played games with playtime |
| **Rewind (8-bit & 16-bit)** | Not available | **16 MB RAM Rewind buffer** — hold the Rewind shortcut to step back through gameplay on compatible 8-bit & 16-bit games |
| **Audio Controls** | Fixed | Choose **Audio Quality** (`Linear` fastest / `Cubic` smooth resampling) and **Audio Latency** (`Normal ~41 ms` / `Low ~20 ms`), plus mono audio speed fix |
| **Save Management** | Basic | **Delete Save** directly from the menu, **crash-proof Save States** (fixed background save crash), **Undo Load**, and automatic `.sav.bak` backups |
| **Menu Polish & Controls** | Basic | **Menu Haptics** toggle (short vibration pulse on navigation), **Timezone** selector for NTP & clock, **Turbo button bindings** (`FC/GBA/GBC/MGBA/PKM/SGB`), and **Screen Position** (`Center` / `Top` / `Bottom`) |
| **Cheats & RetroAchievements** | Basic | **Two-Layer Cheats Engine** (Libretro + RAM, up to 4,096 entries with Hardcore warning) + offline RetroAchievements tracking & sound/notification controls |
| **Performance & Overclock** | Fixed defaults | **Stability-first defaults (`1488 MHz / 400 MHz`)** on all heavy cores — optional per-game CPU/GPU Overclock (`1524 / 1608 MHz`, `480 MHz GPU`) + **`HW Info` live monitor** |
| **TV Output (HDMI OUT)** | Basic | **HDMI video & audio output** controls directly in `Settings → System → HDMI` (plus option to turn off the handheld screen while playing on TV) |
| **USB Accessories & Wi-Fi** | Limited | Plug in **USB gamepads** (Xbox, 8BitDo, Sony, Logitech & more), **USB audio**, **USB Ethernet**, and **USB Wi-Fi dongles** with an on-screen network scanner & controller keyboard |
| **About & Overhead** | Standard | Shows **`MiaUI Extended Extreme`** in **Settings → About**, and **Debug Log is OFF by default** for zero background drag |

---

## Web Manager Screenshots

| Box Art & Descriptions Scraper | Cheats Hub |
| :---: | :---: |
| ![WebUI Scraper](docs/assets/webui_scraper_live.png) | ![WebUI Cheats](docs/assets/webui_cheats_live.png) |

| 48-System BIOS Manager | File Manager |
| :---: | :---: |
| ![WebUI BIOS](docs/assets/webui_bios_mock.png) | ![WebUI Files](docs/assets/webui_files_mock.png) |

| USB Wi-Fi Settings |
| :---: |
| ![WebUI Wi-Fi](docs/assets/webui_wifi_mock.png) |

---

## Feature Guides

Every major feature has its own guide:

- [**Installation Guide**](docs/installation.md) — Flash the SD image OR upgrade safely with `Updater.pak`
- [**Build Your Own SD Image**](docs/build-full-image.md) — Reproducible script to combine any MiaUI `v3.0.x` image with this package
- [**Emulators & All 20 Cores**](docs/emulators-and-cores.md) — PSP, Sega Saturn, N64, Dreamcast, PSX, Arcade & 2D cores, ROM formats, and BIOS tips
- [**Web Manager: Scraper, Cheats, Files & BIOS**](docs/webui-scraper-and-cheats.md) — Download cover art, game descriptions, and cheats right from your phone or PC browser
- [**Shaders & Overlays**](docs/shaders-and-overlays.md) — Press `Y` to pick CRT/LCD shaders and crisp `640×480` frames
- [**Performance & Overclocking**](docs/performance-and-oc.md) — Why `1488 / 400 MHz` is the default and how to enable optional per-game OC
- [**HDMI OUT & Display Settings**](docs/hdmi-and-display.md) — Play on your TV with video, audio, and screen positioning controls
- [**USB Wi-Fi, Gamepads & Accessories**](docs/usb-wifi-and-controllers.md) — Supported Wi-Fi dongles, on-screen keyboard, SSH/SFTP, and USB controllers
- [**Saves, Cheats & Stability**](docs/saves-cheats-and-stability.md) — Save states, Undo Load, RetroAchievements, crash safety, and why Debug Log stays off
- [**Credits, Sources & Licenses**](docs/credits-and-licenses.md) — Full recognition of base MiaUI, kernel, and all 20 core authors

---

## Quick Start

### Option A — Flash a Fresh microSD Card (Recommended for New Installs)
1. Download `MiaUI-Extended-Extreme_v1.0.0.img.gz` from the [**v1.0.0 Release**](https://github.com/v3n0m3n0/MiaUI-Extended-Extreme-RG35XX/releases/tag/v1.0.0).
2. Flash it directly to your microSD card using **BalenaEtcher**, **Rufus**, or **Raspberry Pi Imager** (no need to extract manually).
3. Insert the card into your RG35XX (TF1 slot), boot once, then add your own legal ROMs and BIOS files.

### Option B — Upgrade an Existing MiaUI `v3.0.0–v3.0.2` Card
1. Download `MiaUI-Extended-Extreme_v1.0.0.zip`.
2. Unzip it and copy the `Updater.pak` folder into `/Tools/` on your SD card (for example, `TF1:/userdata/Tools/Updater.pak` or `TF2:/Tools/Updater.pak`).
3. Make sure your battery is above **30%** (or plugged in), open **Tools → Updater**, and follow the prompts. Your **ROMs, saves, BIOS files, and custom shaders/overlays are preserved**.

---

## Credits & License

This is an unofficial community release built on top of open-source work:
- **Base Firmware:** [**MiaUI `v3.0.0`**](https://github.com/miaui-cfw/MiaUI-GPU-RG35XX) (with selected fixes and features integrated from **MiaUI `v3.0.2`**) by the **`miaui-cfw`** author.
- **Linux Kernel Base:** [`rg35xx-cfw/s500_kernel`](https://github.com/rg35xx-cfw/s500_kernel).
- **Emulators & Cores:** Full individual credits and license links for all **20 included cores** are listed in [**`docs/credits-and-licenses.md`**](docs/credits-and-licenses.md) and [**`NOTICE`**](NOTICE).

Distributed under the [**GNU General Public License v3.0**](LICENSE), **WITHOUT ANY WARRANTY**. Complete corresponding source code and patches for all modifications are published alongside the release as `MiaUI-Extended-Extreme-src_v1.0.0.tar.gz`.
