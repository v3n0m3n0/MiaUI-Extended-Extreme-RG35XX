# Installation Guide

There are two easy ways to install **MiaUI Extended Extreme** on your **Anbernic RG35XX (OG / 2023)**.

> **Before you start:** Back up your saves (`Saves/`), BIOS files (`Bios/`), and ROMs (`Roms/`) if you are updating an existing card. No copyrighted games or BIOS files are included in this release.

---

## Option 1 — Flash a Fresh microSD Card (Recommended)

Use this if you want a clean install that works just like the original MiaUI image.

1. Download **`MiaUI-Extended-Extreme_v1.0.0.img.gz`** from the [Releases page](https://github.com/v3n0m3n0/MiaUI-Extended-Extreme-RG35XX/releases/tag/v1.0.0).
2. Open **BalenaEtcher**, **Rufus**, or **Raspberry Pi Imager** on your computer.
3. Select the downloaded `.img.gz` file (you do not need to decompress it manually) and choose your microSD card (16 GB or larger recommended).
4. Start flashing and wait until verification finishes.
5. Insert the card into the **TF1 (OS)** slot of your RG35XX and turn it on.
6. Copy your games into the matching folders under `/userdata/Roms/` (or on your second SD card in TF2) and your BIOS files into `/userdata/Bios/`.

---

## Option 2 — Upgrade an Existing MiaUI `v3.0.0–v3.0.2` Card

Use this if you already have MiaUI `v3.0.0`, `v3.0.1`, or `v3.0.2` installed and want to keep all your games, saves, BIOS files, and personal settings.

1. Download **`MiaUI-Extended-Extreme_v1.0.0.zip`** from the [Releases page](https://github.com/v3n0m3n0/MiaUI-Extended-Extreme-RG35XX/releases/tag/v1.0.0).
2. Unzip it and copy the **`Updater.pak`** folder into the `Tools` folder on your SD card (`TF1:/userdata/Tools/Updater.pak` or `TF2:/Tools/Updater.pak`).
3. Make sure your battery is above **30%** (or plug in a charger).
4. On your RG35XX, go to **Tools → Updater** and confirm installation.
5. When it finishes, the console restarts automatically with the Extreme KERNEL, all 20 cores, shaders, overlays, Web Manager, and updated settings.
   - Your existing **ROMs, saves, BIOS files, and custom shaders/overlays** are kept untouched.
   - **Debug Log** is automatically turned off to keep gameplay smooth.

---

## After First Boot

- **Add your games:** Place ROMs into the matching folders under `/userdata/Roms/` (or on a second microSD card in slot **TF2**, including **exFAT** cards).
- **Add your BIOS files:** Place required BIOS files in `/userdata/Bios/`. You can check what is installed or missing across 48 systems from the **Web Manager**.
- **Set your clock & preferences:** Open **Settings → System** to pick your **Timezone**, toggle **Menu Haptics**, and adjust **HDMI OUT** if you play on a TV.
- **Customize your games:** Press **`Y`** on any game to view its cover art, description, and playtime, press **`START`** for the quick recent-games switcher, or press **`Y`** inside the pause menu to pick a screen shader.
- **Manage wirelessly:** Plug in a compatible USB Wi-Fi dongle (or connect to a PC via USB), open **Settings → Network**, and use the **Web Manager** in your browser to upload covers, descriptions, cheats, and files.
