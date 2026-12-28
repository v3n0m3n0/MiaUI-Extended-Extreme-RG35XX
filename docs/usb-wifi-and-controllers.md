# USB Wi-Fi, Gamepads & Accessories

The **Extreme KERNEL** ships with **38 ready-to-use USB and Wi-Fi drivers** (`31` USB + `7` Wi-Fi) so you can connect wireless dongles, wired/wireless USB controllers, audio adapters, and Ethernet cables on demand.

---

## USB Wi-Fi Dongles
Compatible chipsets include popular **RTL8188EU / RTL8188EUS / RTL8188ETV** and **RTL8723BU** mini USB adapters.

### How to Connect
1. Open **Settings → Network**.
2. Switch connection mode to **Wi-Fi** *(after plugging in your dongle with a USB-C OTG adapter)*.
3. Use **Scan Wi-Fi Networks** to pick your network and type the password with the on-screen controller keyboard.
4. Once connected:
   - Your clock syncs automatically via **NTP**.
   - **Web Manager** is reachable from any phone/PC browser at the displayed IP address (`http://<ip>`).
   - **SSH / SFTP** is ready for quick file transfers.

---

## USB Host (OTG) — Gamepads, Audio & Ethernet
Switch **Settings → Network** to **USB Host (OTG)** when using non-Wi-Fi accessories:
- **USB Gamepads:** Xbox One / Xbox 360 (wired & wireless receivers), 8BitDo, PowerA, GameSir, ShanWan, Razer, PDP, Hori, Logitech, and standard Sony/HID controllers.
- **USB Audio:** Plug in USB headsets or DAC adapters.
- **USB Ethernet:** Wired network adapter support for fast transfers.
- **USB Charge Only:** Switch back to this mode when unplugging accessories to minimize battery drain.

> **Tip:** Always switch back to **Charge Only** before swapping between a USB Wi-Fi dongle, flash drive, or PC cable.
