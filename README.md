# Cyber Controller guides

[Start here](docs/start-here.md) if you're connecting a board for the first time.
If something stopped halfway through, [check the last message](docs/setup-troubleshooting.md)
before trying another write.

These guides follow the [dev workspace](https://github.com/LxveAce/cyber-controller/tree/dev).
Your installed version may differ. Each project has a printable copy.

- To read a board, open **Device > Dashboard**. Select its port under **Devices** and click **Connect**.
- To change firmware, leave the port free. Open **Device > Firmware** and search by project name.
  **Not available from this workspace** gives the reason when there's no **Flash** button.
- To make a PC boot stick, open **Device > Software OS**. The page prints a command.
  Running it can erase the entire drive.

Use only equipment and networks you own or have explicit permission to test.
Deauth can disconnect people. Evil Portal can collect private input. Never transmit interference.
Read the [safety notice](DISCLAIMER.md) before you start.

## Find a project (30 guides)

### ESP32

| Guide | What to look for | Print |
|---|---|---|
| [AirTag Scanner](guides/airtag-scanner.md) | Source only. Check the CYD fork for the touchscreen. | [PDF](pdf/airtag-scanner.pdf) |
| [BlueJammer-V2 - ESP32 engine](guides/bluejammer-esp32.md) | LAB-ONLY / illegal to operate. Engine, illegal-tx. | [PDF](pdf/bluejammer-esp32.pdf) |
| [Bruce](guides/bruce.md) | Standalone build or LAUNCHER loader | [PDF](pdf/bruce.pdf) |
| [Chasing Your Tail NG](guides/chasing-your-tail-ng.md) | Source only. Linux and Kismet, no ESP32 image. | [PDF](pdf/chasing-your-tail-ng.pdf) |
| [ESP32 Bit Pirate](guides/esp32-bit-pirate.md) | Board-specific ESP32-S3 build | [PDF](pdf/esp32-bit-pirate.pdf) |
| [ESP32 Marauder](guides/marauder.md) | CYD display sizes and USB layouts | [PDF](pdf/marauder.pdf) |
| [ESP32-DIV](guides/esp32-div.md) | Classic CYD, v1 or S3 v2 | [PDF](pdf/esp32-div.pdf) |
| [Flock-You](guides/flock-you.md) | Source only. Reading an existing board's ALPR report. | [PDF](pdf/flock-you.pdf) |
| [GhostESP](guides/ghost-esp.md) | Cardputer versus Cardputer ADV | [PDF](pdf/ghost-esp.pdf) |
| [HaleHound](guides/halehound.md) | Source only. Check the CYD revision. | [PDF](pdf/halehound.pdf) |
| [Hydra32 (ESP32-Deauther)](guides/hydra32.md) | DevKit V1 profile. Deauth is lab-only. | [PDF](pdf/hydra32.pdf) |
| [MCLite (MeshCore)](guides/mclite.md) | T-Watch Ultra or T-Deck Plus | [PDF](pdf/mclite.pdf) |
| [Meshtastic](guides/meshtastic.md) | Heltec LoRa V3 or V4 | [PDF](pdf/meshtastic.pdf) |
| [MinigotchiV3](guides/minigotchi-v3.md) | Source only. Look for the renamed ESP32 project. | [PDF](pdf/minigotchi-v3.pdf) |
| [OUI-Spy](guides/oui-spy.md) | Source only. What a vendor match can tell you. | [PDF](pdf/oui-spy.pdf) |
| [Sky-Spy](guides/sky-spy.md) | Source only. Remote ID on S3 or C5. | [PDF](pdf/sky-spy.pdf) |
| [T-REX](guides/t-rex.md) | T-Deck and T-Deck Plus | [PDF](pdf/t-rex.pdf) |

### RTL8720

| Guide | What to look for | Print |
|---|---|---|
| [BlueJammer-V2 - BW16 controller](guides/bluejammer-bw16.md) | LAB-ONLY / illegal to operate. Controller, illegal-tx. | [PDF](pdf/bluejammer-bw16.pdf) |
| [BW16 Deauther (RTL8720DN)](guides/bw16-deauther.md) | Realtek ImageTool message. Deauth is lab-only. | [PDF](pdf/bw16-deauther.pdf) |

### Flipper Zero

| Guide | What to look for | Print |
|---|---|---|
| [Flipper Zero - Momentum](guides/flipper-momentum.md) | qFlipper and the separate SD resources | [PDF](pdf/flipper-momentum.pdf) |
| [Flipper Zero - Unleashed](guides/flipper-unleashed.md) | Custom package and internal backup | [PDF](pdf/flipper-unleashed.pdf) |

### Hotspot

| Guide | What to look for | Print |
|---|---|---|
| [RayHunter](guides/rayhunter.md) | Device > Dashboard > Orbic / rayhunter | [PDF](pdf/rayhunter.pdf) |

### Raspberry Pi

| Guide | What to look for | Print |
|---|---|---|
| [Kali Linux ARM](guides/kali-arm.md) | ARM directory only. No single Pi image. | [PDF](pdf/kali-arm.pdf) |
| [Pwnagotchi](guides/pwnagotchi.md) | SD writing unavailable in this workspace | [PDF](pdf/pwnagotchi.pdf) |
| [RaspyJack](guides/raspyjack.md) | Installer only. No bootable image. | [PDF](pdf/raspyjack.pdf) |

### PC boot sticks

| Guide | What to look for | Print |
|---|---|---|
| [Arch Linux (USB)](guides/arch-usb.md) | Arch Linux installer for x86_64 | [PDF](pdf/arch-usb.pdf) |
| [Kali Linux (USB)](guides/kali-linux-usb.md) | Kali Linux (Live) for amd64 | [PDF](pdf/kali-linux-usb.pdf) |
| [Tails OS (USB)](guides/tails-usb.md) | Tails and the erase question | [PDF](pdf/tails-usb.pdf) |

### Local files and incident reports

| Guide | What to look for | Print |
|---|---|---|
| [Custom / local .bin](guides/custom-local-bin.md) | No local file picker on Firmware | [PDF](pdf/custom-local-bin.pdf) |
| [Jammer Detection](guides/jammer-detection.md) | Hunt > Incidents. Check a report after an outage. | [PDF](pdf/jammer-detection.pdf) |

## About these guides

[What support means](docs/support-levels.md) explains what a profile or a verified write tells you.
See [coverage](COVERAGE.md) for the profile count and the projects without guides.

The [MIT license](LICENSE) covers the guides. The projects they describe keep their own licenses.
[Contributing](CONTRIBUTING.md) explains how to update the text and PDFs.
See the [changelog](CHANGELOG.md) for earlier versions.

For help, visit [Discord](https://discord.gg/lxvelabs) or [Cyber Controller](https://cybercontroller.org).
Contact [LxveAce](https://github.com/LxveAce) at lxveace@proton.me or
[LxveLabs](https://lxvelabs.com) at LxveLabs@proton.me for business inquiries.

Hardware support by [PCBWay](https://www.pcbway.com). [LxveAce](https://lxveace.com) and
LxveLabs are working with PCBWay on a multi-radio ESP32 board.
