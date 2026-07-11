# Guide coverage & backlog

Use this list to find Cyber Controller profiles that still need a guide.
[README.md](README.md) lists published guides. `tools/build_readme.py` builds that index.

- **Shipped profiles:** 42 (`cyber-controller/src/config/profiles/*.json` — the SSOT).
- **Published guides:** 30 = **26 profile guides + 3 bootable-OS guides (Arch, Kali USB, Tails) + 1 detector guide
  (Jammer Detection)**. The OS and detector guides sit beyond the flash-profile set.
- **Profiles without a guide yet:** 16 (below).

> Keep the "42" in sync with the app and with `APP_PROFILE_COUNT` in `tools/build_readme.py` whenever Cyber
> Controller adds or drops a profile.
>
> The facts below are pulled straight from each profile's JSON (backend / board / chip / upstream repo) and are safe to
> rely on. The buy → build → flash → integrate → troubleshoot walkthrough must be
> **verified against the real device** before publishing (the repo's `verify:` discipline). Those steps are marked TODO.
> Several profiles cover offensive or regulated functions (deauth, BadUSB). Their guides must lead with the **authorized-use / your-own-
> gear** frame, same as the existing ⚠ entries. The two lab-only jammer profiles must stay **flash-and-study only**: no
> transmit or wiring/build content, matching how the BlueJammer entries are handled.

## Backlog (profiles needing a guide)

| Profile (id) | Category | Backend | Board / chip | Upstream | Notes for the guide author |
|---|---|---|---|---|---|
| `ble_collector` | ESP32 (M5) | esptool | M5Stack Core2 / Fire / Basic / CoreS3, Odroid-GO, esp32/esp32s3, 16MB | [tobozo/ESP32-BLECollector](https://github.com/tobozo/ESP32-BLECollector) | Passive BLE advertisement logger to SD. Detector-only (🛡) — no offensive actions. |
| `bluestress` | ESP32 | esptool | ESP32-WROOM-32 (NodeMCU / DevKit) + nRF24L01 | [LxveAce/BlueStress](https://github.com/LxveAce/BlueStress) | ⚠ **LAB-ONLY / illegal to operate** (FCC 47 U.S.C. §333). Flash-and-study only — no transmit or wiring/build content; lead with the lawful-use frame, same as the BlueJammer guides. |
| `drone_mesh_mapper` | ESP32 | esptool | Seeed Xiao ESP32-C3 / ESP32-S3 (dual) | [colonelpanichacks/drone-mesh-mapper](https://github.com/colonelpanichacks/drone-mesh-mapper) | Passive WiFi Drone Remote-ID detector (🛡 lawful airspace monitoring). |
| `esp32_wardriver` | ESP32 | esptool | Espressif ESP32-C5-DevKitC-1 v1.2, esp32c5, 4MB | [justcallmekoko/ESP32DualBandWardriver](https://github.com/justcallmekoko/ESP32DualBandWardriver) | Passive dual-band WiGLE logging. Note wardriving legality varies by jurisdiction. |
| `esp32_wifi_pentest` | ESP32 | esptool | ESP32 DevKit (WROOM), esp32, 4MB | [risinek/esp32-wifi-penetration-tool](https://github.com/risinek/esp32-wifi-penetration-tool) | Wi-Fi pentest suite; **authorized-use frame** (deauth/handshake capture). HW-validated on COM19 per the app. |
| `esp8266_deauther` | ESP8266 | esptool | Wemos D1 mini / NodeMCU / DSTIKE, esp8266, 4MB | [SpacehuhnTech/esp8266_deauther](https://github.com/SpacehuhnTech/esp8266_deauther) | Classic Spacehuhn deauther; **authorized-use frame** (⚠ offensive). Distinct from Hydra32 (ESP32-Deauther). |
| `esp_at` | ESP32 | esptool | ESP32-WROOM / WROVER / S2 / S3 / C3 (per-board factory .bin) | [espressif/esp-at](https://github.com/espressif/esp-at) | Espressif AT-command Wi-Fi/BT firmware. Note the per-board factory image + offsets. |
| `flipper_roguemaster` | Flipper Zero | qflipper | Flipper Zero, stm32wb55, 1MB | [RogueMaster/flipperzero-firmware-wPlugins](https://github.com/RogueMaster/flipperzero-firmware-wPlugins) | Same install model as Momentum/Unleashed (package → qFlipper); no multi-file esptool flow. |
| `m5gotchi` | ESP32 (M5) | esptool | M5Cardputer / M5Stick-S3, esp32s3, 8MB | [Devsur11/M5Gotchi](https://github.com/Devsur11/M5Gotchi) | Pwnagotchi-style on M5; keyboard/display board variants. |
| `m5stick_nemo` | ESP32 (M5) | esptool | M5StickC Plus2 (esp32) / M5Cardputer / M5Stick-S3 (esp32s3), 8MB | [n0xa/m5stick-nemo](https://github.com/n0xa/m5stick-nemo) | Multi-tool for M5 sticks; note per-board chip + flash_mode (dio vs qio) differences. |
| `meshcore` | ESP32 | esptool | Heltec LoRa32 V3, Station G2, Xiao ESP32-C3, M5 Unit C6L, LilyGo T-Beam (+ SX1262/SX1276 LoRa) | [meshcore-dev/MeshCore](https://github.com/meshcore-dev/MeshCore) | Mainline MeshCore companion LoRa mesh. Distinct from the MCLite build already documented; needs an external LoRa module per board. |
| `nautilus` | ESP32 | esptool | LilyGo T-Embed CC1101, esp32s3, 16MB (+ CC1101) | [n0xa/Nautilus-Firmware](https://github.com/n0xa/Nautilus-Firmware) | Sub-GHz RF firmware; requires the onboard CC1101. |
| `nrf_bluenullifier2` | ESP32 | esptool | NodeMCU-32S (ESP32-WROOM-32) + nRF24L01 | [wirebits/nrfBlueNullifier](https://github.com/wirebits/nrfBlueNullifier) | ⚠ **LAB-ONLY / illegal to operate.** Flash-and-study only — no transmit or wiring/build content; lawful-use frame required. |
| `porkchop` | ESP32 (M5) | esptool | M5Cardputer (esp32s3, 8MB) | [0ct0sec/M5PORKCHOP](https://github.com/0ct0sec/M5PORKCHOP) | M5Cardputer tool; single board/chip. The profile's real-hardware flash offset was hardware-gated — confirm with owner whether to document it yet. |
| `rnode` | ESP32 | esptool | `verify:` supported boards from the profile variants + upstream | [markqvist/RNode_Firmware](https://github.com/markqvist/RNode_Firmware) | Reticulum LoRa radio interface. Board list comes from `variants_for_chip` — confirm before writing. |
| `wifi_duck` | ESP8266 | esptool | DSTIKE WiFi Duck / Malduino W (esp8266 half), 4MB | [SpacehuhnTech/WiFiDuck](https://github.com/SpacehuhnTech/WiFiDuck) | BadUSB / keystroke-injection; **authorized-use frame** (⚠). ESP8266 half; flashed @0x0. |

## How to add a guide
1. Write `guides/<name>.md` following an existing guide's shape (what to buy → build → flash → **Cyber Controller
   profile** → troubleshooting), citing the exact `src/config/profiles/<id>.json` facts. Mark unverified steps `verify:`.
2. Add the entry to the guide index **data**, then regenerate: `python tools/build_readme.py`; build the PDF:
   `python tools/build_pdfs.py`.
3. These read best when they're written against the real hardware, so verify each step on the actual device
   before publishing. Open an issue or draft PR to claim a profile before you start, so two people don't end up
   writing the same guide.
