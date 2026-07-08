# Guide coverage & backlog

Use this list to find Cyber Controller profiles that still need a guide.
[README.md](README.md) lists published guides. `tools/build_readme.py` builds that index.

- **Shipped profiles:** 33 (`cyber-controller/src/config/profiles/*.json` — the SSOT).
- **Published guides:** 30 (see the README tables).
- **Profiles without a guide yet:** 7 (below). Software-OS / detector meta-guides (Arch, Kali USB, Tails, Jammer
  Detection) are additional guides beyond the profile set.

> The facts below are pulled straight from each profile's JSON (backend / board / chip / upstream repo) and are safe to
> rely on. The buy → build → flash → integrate → troubleshoot walkthrough must be
> **verified against the real device** before publishing (the repo's `verify:` discipline). Those steps are marked TODO.
> Several profiles cover offensive or regulated functions (deauth, BadUSB). Their guides must lead with the **authorized-use / your-own-
> gear** frame, same as the existing ⚠ entries.

## Backlog (profiles needing a guide)

| Profile (id) | Category | Backend | Board / chip | Upstream | Notes for the guide author |
|---|---|---|---|---|---|
| `esp32_wifi_pentest` | ESP32 | esptool | ESP32 DevKit (WROOM), esp32, 4MB | [risinek/esp32-wifi-penetration-tool](https://github.com/risinek/esp32-wifi-penetration-tool) | Wi-Fi pentest suite; **authorized-use frame** (deauth/handshake capture). HW-validated on COM19 per the app. |
| `esp8266_deauther` | ESP8266 | esptool | Wemos D1 mini / NodeMCU / DSTIKE, esp8266, 4MB | [SpacehuhnTech/esp8266_deauther](https://github.com/SpacehuhnTech/esp8266_deauther) | Classic Spacehuhn deauther; **authorized-use frame** (⚠ offensive). Distinct from Hydra32 (ESP32-Deauther). |
| `wifi_duck` | ESP8266 | esptool | DSTIKE WiFi Duck / Malduino W (esp8266 half), 4MB | [SpacehuhnTech/WiFiDuck](https://github.com/SpacehuhnTech/WiFiDuck) | BadUSB / keystroke-injection; **authorized-use frame** (⚠). ESP8266 half; flashed @0x0. |
| `flipper_roguemaster` | Flipper Zero | qflipper | Flipper Zero, stm32wb55, 1MB | [RogueMaster/flipperzero-firmware-wPlugins](https://github.com/RogueMaster/flipperzero-firmware-wPlugins) | Same install model as Momentum/Unleashed (package → qFlipper); no multi-file esptool flow. |
| `m5gotchi` | ESP32 (M5) | esptool | M5Cardputer / M5Stick-S3, esp32s3, 8MB | [Devsur11/M5Gotchi](https://github.com/Devsur11/M5Gotchi) | Pwnagotchi-style on M5; keyboard/display board variants. |
| `m5stick_nemo` | ESP32 (M5) | esptool | M5StickC Plus2 (esp32) / M5Cardputer / M5Stick-S3 (esp32s3), 8MB | [n0xa/m5stick-nemo](https://github.com/n0xa/m5stick-nemo) | Multi-tool for M5 sticks; note per-board chip + flash_mode (dio vs qio) differences. |
| `porkchop` | ESP32 (M5) | esptool | M5Cardputer (esp32s3, 8MB) | [0ct0sec/M5PORKCHOP](https://github.com/0ct0sec/M5PORKCHOP) | M5Cardputer tool; single board/chip. |

## How to add a guide
1. Write `guides/<name>.md` following an existing guide's shape (what to buy → build → flash → **Cyber Controller
   profile** → troubleshooting), citing the exact `src/config/profiles/<id>.json` facts. Mark unverified steps `verify:`.
2. Add the entry to the guide index **data**, then regenerate: `python tools/build_readme.py`; build the PDF:
   `python tools/build_pdfs.py`.
3. For device walkthroughs, coordinate with someone who has tested the hardware. Check
   `command-center/COORDINATION.md` before starting to avoid duplicating a guide.
