# Saves, Cheats, Undo Load & Stability

**MiaUI Extended Extreme** focuses on protecting your progress and keeping gameplay consistent across long sessions.

---

## Reliable Save States, Delete Save & Undo Load
- **Crash-Proof Background Saving:** Includes a critical fix for a background save bug that could crash games when saving a save state, SRAM file, or preview thumbnail.
- **Delete Save Slot from Menu:** Remove unwanted save state slots directly from the pause menu with a confirmation prompt.
- **Undo Load:** Accidentally loaded the wrong save state? Open the pause menu and pick **Undo Load** to jump right back to where you were.
- **Automatic SRAM Backups:** Protects in-game battery saves with backup copies (`.sav.bak`) if a game exits unexpectedly.
- **Clear Launch Error Messages:** If a game fails to start (for example a missing BIOS or unsupported file), a readable message appears on screen instead of silently returning to the menu.

## Rewind (8-bit & 16-bit Games)
- Keeps a **16 MB RAM buffer** so you can hold the **Rewind** shortcut to step backward through gameplay in compatible 8-bit and 16-bit titles.
- Automatically disables itself for large save states (`>2 MB`), GL 3D cores, or **RetroAchievements Hardcore** mode to protect performance and memory.

## Audio Quality & Latency Options
- **Audio Quality:** Switch between **`Linear`** (fastest) and **`Cubic`** (smoother Hermite resampling).
- **Audio Latency:** Choose **`Normal`** (`~41 ms`, safest for smooth sound) or **`Low`** (`~20 ms`, tighter response).

## Quality-of-Life Menu Additions
- **Game Info & Playtime (`Y` button):** Press **`Y`** on any game in the library to view its box art, description, and total playtime.
- **Quick Game Switcher (`START` button):** Press **`START`** in the menu to jump between recently played games and check playtime.
- **Menu Haptics:** Optional short vibration pulse while navigating menus (`Settings → System`).
- **Timezone Selector:** Choose your local timezone for accurate clock display and automatic NTP sync (`Settings → System → Time & Date`).

## Two-Layer Cheats Engine
- Works seamlessly with cheats downloaded through the **Web Manager Cheats Hub** (`#cheats`) or placed in `/userdata/Cheats/`.
- Supports standard Libretro cheats and direct RAM cheats (up to **4,096 entries**) with variant switching.
- Warns you before activating cheats if **RetroAchievements Hardcore** mode is enabled.

## RetroAchievements
- Supports offline tracking and syncing via `ra_fetch.py`, plus sound and notification settings in **Quick Menu → MinArch**.

## Debug Log Is OFF by Default
- Background telemetry logging (**Debug Log**) is **disabled by default** and removed during installation so your console stays responsive with zero extra SD card writes during gameplay.
