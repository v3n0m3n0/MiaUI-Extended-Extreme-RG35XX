# Emulators & All 20 Included Cores

**MiaUI Extended Extreme** comes with **20 ready-to-play emulator cores** covering classic handhelds, 8/16-bit consoles, arcades, and 3D systems — including **Sega Saturn** and **PSP**.

> **Default Clock Policy:** All heavy 3D/CD systems (**PSP, Sega Saturn, N64, Dreamcast, PlayStation**) run at **`1488 MHz CPU / 400 MHz GPU`** by default for rock-solid stability and cool temperatures. You can optionally raise CPU/GPU speed per game inside the in-game menu.

---

## Heavy & 3D Systems

| System | Core | Highlights & Practical Tips |
| :--- | :--- | :--- |
| **PlayStation Portable (PSP)** | `ppsspp_libretro.so` *(default)* | Tuned for RG35XX RAM and smoothness. Includes a **30 FPS limiter** for games built around 30 FPS (like *GTA: Liberty City Stories*), accurate FPS HUD, and **`L2 + D-Pad`** mode to use both analog movement and D-pad shortcuts (e.g., changing radio stations/weapons). Use `.chd` or `.iso`/`.cso` in `/userdata/Roms/PSP/`. |
| **PSP (Experimental)** | `ppsspp_xtreme_libretro.so` | Optional alternative PSP core included for testing games that behave differently on the standard PPSSPP core. **Labeled Experimental.** |
| **Sega Saturn (SS)** | `yabadabadoo_libretro.so` | Full-width Aspect scaling, clean audio threading, automatic frameskip, and `4M_ram` default cartridge. Use **Redump `.chd`** or **`.cue + .bin`** (MP3 tracks are not supported). Place Saturn BIOS in `/userdata/Bios/SS/`. |
| **Nintendo 64 (N64)** | `parallel_n64_libretro.so` | Uses the fast **Glide64** plugin at `640×480` with enhanced audio and D-pad-to-stick mapping so games like *Super Mario 64* and *GoldenEye 007* play smoothly right out of the box. |
| **Sega Dreamcast (DC)** | `km_morpheuscast_xtreme_libretro.so` | Tuned `640×480` defaults with fast GD-ROM loading and vertex fog. Use `.chd` or `.cdi`/`.gdi` dumps and proper Dreamcast BIOS files in `/userdata/Bios/DC/`. |
| **PlayStation (PSX)** | `pcsx_rearmed_libretro.so` | Reliable memory card resume and smooth crackle-free audio (`spu_thread` tuned for consistent timing). Works great with `.chd`, `.pbp`, and `.cue + .bin`. |

## Arcade Systems

| System | Core | Notes |
| :--- | :--- | :--- |
| **FinalBurn Neo** | `fbneo_libretro.so` | Tuned arcade-only build supporting `.zip`, `.7z`, and `.chd` with fixed RGB565 colors. |
| **MAME 2003 Xtreme Amped** | `km_mame2003_xtreme_amped_libretro.so` | Optimized classic arcade build with smooth frameskip and fixed colors. |

## Handheld & 2D Consoles (12 Cores)

| System(s) | Core |
| :--- | :--- |
| Game Boy Advance (GBA) | `gpsp_libretro.so` *(fast default)* & `mgba_libretro.so` *(high accuracy)* |
| Game Boy / Game Boy Color | `gambatte_libretro.so` |
| Nintendo (NES / FDS) | `fceumm_libretro.so` |
| Super Nintendo (SNES) | `snes9x_libretro.so` & `chimerasnes_libretro.so` |
| Sega Mega Drive / Genesis / Master System / Game Gear / CD / 32X | `genesis_plus_gx_libretro.so` & `picodrive_libretro.so` |
| PC Engine / TurboGrafx-16 | `mednafen_pce_fast_libretro.so` |
| Virtual Boy | `mednafen_vb_libretro.so` |
| WonderSwan / Color | `mednafen_wswan_libretro.so` |
| PICO-8 | `fake08_libretro.so` |

---

## Tip: Switching Cores Per Game
If a game works better on an alternative core (for example `mgba` instead of `gpsp`, or `genesis_plus_gx` instead of `picodrive`), open the game's quick options in the menu and pick the alternate core for that folder or title.
