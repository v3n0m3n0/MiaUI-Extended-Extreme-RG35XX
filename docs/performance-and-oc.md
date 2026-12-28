# Performance & Overclocking

**MiaUI Extended Extreme** is tuned for **stability first, speed second** — so every game runs smoothly and cool without surprise freezes.

---

## Default Clock Policy (`1488 MHz / 400 MHz`)
All heavy systems ship with the same reliable starting settings:
- **PSP** (`PPSSPP`) — `1488 MHz CPU / 400 MHz GPU`
- **Sega Saturn** (`Yabadabadoo`) — `1488 MHz CPU / 400 MHz GPU`
- **Nintendo 64** (`Parallel-N64`) — `1488 MHz CPU / 400 MHz GPU`
- **Sega Dreamcast** (`MorpheusCast Xtreme`) — `1488 MHz CPU / 400 MHz GPU`
- **PlayStation** (`PCSX-ReARMed`) — `1488 MHz CPU / 400 MHz GPU`

Lighter 8/16-bit consoles and handhelds run at lower clocks (`Normal` / `1200 MHz`) to save battery and keep the console cool.

---

## Optional Per-Game Overclocking
If one demanding 3D title needs a little extra boost, you can raise clocks **just for that game**:
1. Open the pause menu (**MENU**) while playing.
2. Go to **Options → Frontend → CPU Speed** and select **`Overclock` (`1524 MHz`)**.
3. Once CPU Speed is set to `Overclock` (or higher), **`GPU Speed`** unlocks — switch it to **`Overclock` (`480 MHz`)** for extra 3D smoothness.
4. Save the setting **per game** so the rest of your library stays on the cooler default.

## Extreme OC (`1608 MHz`) Safety Gate
For enthusiasts who want to test maximum speed, **`Extreme` (`1608 MHz`)** is available with a **double confirmation prompt** (for the current session only). Higher clocks increase heat and battery drain, and not every chip behaves identically — stick to `1488 / 400 MHz` if you notice any instability.

## Optional ZRAM (`128 MB`)
Inside **Settings → System → ZRAM (128 MB LZ4)** you can toggle compressed swap memory on or off. It starts **Off** by default to maximize free CPU time; turn it on if you experiment with heavy memory-hungry titles.
