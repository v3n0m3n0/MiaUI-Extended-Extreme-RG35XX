# Credits, Upstream Authors & Licenses

**MiaUI Extended Extreme** is an unofficial community release built entirely on top of generous open-source work. All credit for the base firmware, kernel foundation, and emulator cores belongs to their respective authors.

> **Disclaimer:** This project is **not affiliated with** `miaui-cfw`, Anbernic, or any emulator author, and is provided **WITHOUT ANY WARRANTY**. No copyrighted ROMs or BIOS files are included.

---

## Base Firmware, Kernel & Frontend

| Project | Author / Source | Role in MiaUI Extended Extreme | License |
| :--- | :--- | :--- | :--- |
| **MiaUI (`v3.0.0` & `v3.0.2`)** | [`miaui-cfw/MiaUI-GPU-RG35XX`](https://github.com/miaui-cfw/MiaUI-GPU-RG35XX) | Base firmware, GPU display stack, `v3.0.2` fixes (Launch Error Modal, Quick Menu, Screen Position, crash handler, mmap save states) | GPL-3.0 |
| **s500_kernel (`Linux 3.10.37`)** | [`rg35xx-cfw/s500_kernel`](https://github.com/rg35xx-cfw/s500_kernel) | Base Linux kernel for Actions ATM7059 / Anbernic RG35XX (OG) | GPL-2.0 |
| **MinUI / picoarch heritage** | [`shauninman/MinUI`](https://github.com/shauninman/MinUI) | Minimalist frontend design principles | GPL-3.0 / MIT |
| **rcheevos** | [`RetroAchievements/rcheevos`](https://github.com/RetroAchievements/rcheevos) | Offline RetroAchievements evaluation & hashing | MIT |
| **Overlays & Community Assets** | Koriki / RedOnion communities | Curated `640×480` frames and filters | Various open licenses |

---

## All 20 Included Emulator Cores

| Core Binary | System(s) | Original Authors / Project | License |
| :--- | :--- | :--- | :--- |
| `ppsspp_libretro.so` | PlayStation Portable | Henrik Rydgård (`hrydgard`) & PPSSPP contributors | GPL-2.0+ |
| `ppsspp_xtreme_libretro.so` *(Experimental)* | PlayStation Portable | PPSSPP / community Xtreme contributors | GPL-2.0+ |
| `yabadabadoo_libretro.so` | Sega Saturn | Yabadabadoo / Yabause contributors | GPL-2.0+ |
| `parallel_n64_libretro.so` | Nintendo 64 | Libretro / Mupen64Plus / Glide64 contributors | GPL-2.0+ |
| `km_morpheuscast_xtreme_libretro.so` | Sega Dreamcast | KMFDManic / Flycast / Reicast contributors | GPL-2.0+ |
| `pcsx_rearmed_libretro.so` | PlayStation | notaz & Libretro contributors | GPL-2.0+ |
| `fbneo_libretro.so` | Arcade | FinalBurn Neo & KMFDManic contributors | Non-commercial / FBNeo |
| `km_mame2003_xtreme_amped_libretro.so` | Arcade | MAME & KMFDManic contributors | GPL-2.0+ |
| `gpsp_libretro.so` | Game Boy Advance | Exophase & Libretro contributors | GPL-2.0+ |
| `mgba_libretro.so` | Game Boy Advance | endrift & mGBA contributors | MPL-2.0 |
| `gambatte_libretro.so` | GB / GBC | sinamas & Libretro contributors | GPL-2.0+ |
| `fceumm_libretro.so` | NES / FDS | FCEUX & Libretro contributors | GPL-2.0+ |
| `snes9x_libretro.so` | SNES | Snes9x team & Libretro contributors | Non-commercial / Snes9x |
| `chimerasnes_libretro.so` | SNES | Libretro contributors | Non-commercial / Snes9x |
| `genesis_plus_gx_libretro.so` | Mega Drive / SMS / GG / CD | Eke-Eke & Libretro contributors | Non-commercial / GPL |
| `picodrive_libretro.so` | Mega Drive / 32X / CD / SMS | notaz / irixxxx & Libretro contributors | MAME / GPL-compatible |
| `mednafen_pce_fast_libretro.so` | PC Engine / TG-16 | Mednafen & Libretro contributors | GPL-2.0+ |
| `mednafen_vb_libretro.so` | Virtual Boy | Mednafen & Libretro contributors | GPL-2.0+ |
| `mednafen_wswan_libretro.so` | WonderSwan / Color | Mednafen & Libretro contributors | GPL-2.0+ |
| `fake08_libretro.so` | PICO-8 | jtothebell & Libretro contributors | MIT |

---

## Source Code Availability
Corresponding source code, kernel configuration, patches, and build scripts for modifications made in **MiaUI Extended Extreme** are published in the release asset:
- **`MiaUI-Extended-Extreme-src_v1.0.0.tar.gz`**

Full license text is included in [`LICENSE`](../LICENSE).
