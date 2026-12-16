# Cyber Controller guides

[Start here](docs/start-here.md) if you're connecting a board for the first time.
If something stopped halfway through, [check the last message](docs/setup-troubleshooting.md)
before trying another write.

These guides follow [the development version](https://github.com/LxveAce/cyber-controller/tree/dev)
for 2.1. The source says `2.1.0-beta.1`. It hasn't been released.
The latest [release](https://github.com/LxveAce/cyber-controller/releases/tag/v2.0.1) is 2.0.1.
Each guide below has a printable copy.

## Where to start

- [Windows Setup](guides/windows-setup.md) explains which parts to keep and how to add one later.
- [Board warnings and STOP ALL](guides/board-warnings.md) explains what a pending stop means.
  Check the equipment even when the app says **Sent**.
- [Firmware and backups](guides/firmware.md) covers build choice and recovery.
  For your own binary, use [Your firmware files](guides/custom-local-bin.md).
- [Scanner Nodes](guides/quartermaster-node.md) is for Quartermaster boards.
  [Wireless node records](guides/wireless-nodes.md) and [Meshtastic](guides/meshtastic.md)
  share **Device > Mesh** but use separate systems.
- [Software radio](guides/radio.md) covers reception and recordings.
  Use [Drive](guides/surveys.md) for survey files and [Map](guides/maps.md) for trails and offline tiles.
- For a [PC boot stick](#pc-boot-sticks), open **Device > Software OS**.
  Preparation leaves the drive alone. Writing erases every volume.

Use only equipment and networks you own or have explicit permission to test.
Deauth can disconnect people. Evil Portal can collect private input. Never transmit interference.
Read the [safety notice](DISCLAIMER.md) before you start.

## Guide index (39 guides)

### ESP32

| Guide | What to look for | Print |
|---|---|---|
| [AirTag Scanner](guides/airtag-scanner.md) | Source only. Check the CYD fork for the touchscreen. | [PDF](pdf/airtag-scanner.pdf) |
| [BlueJammer-V2 - ESP32 engine](guides/bluejammer-esp32.md) | LAB-ONLY / illegal to operate. Engine, illegal-tx. | [PDF](pdf/bluejammer-esp32.pdf) |
| [Bruce](guides/bruce.md) | Standalone build or LAUNCHER loader | [PDF](pdf/bruce.pdf) |
| [Chasing Your Tail NG](guides/chasing-your-tail-ng.md) | Tail Detect scores and the separate Linux analyzer | [PDF](pdf/chasing-your-tail-ng.pdf) |
| [ESP32 Bit Pirate](guides/esp32-bit-pirate.md) | Board-specific ESP32-S3 build | [PDF](pdf/esp32-bit-pirate.pdf) |
| [ESP32 Marauder](guides/marauder.md) | CYD display sizes and USB layouts | [PDF](pdf/marauder.pdf) |
| [ESP32-DIV](guides/esp32-div.md) | Classic CYD, v1 or S3 v2 | [PDF](pdf/esp32-div.pdf) |
| [Flock-You](guides/flock-you.md) | Source only. Reading an existing board's ALPR report. | [PDF](pdf/flock-you.pdf) |
| [GhostESP](guides/ghost-esp.md) | Cardputer versus Cardputer ADV | [PDF](pdf/ghost-esp.pdf) |
| [HaleHound](guides/halehound.md) | Source only. Check the CYD revision. | [PDF](pdf/halehound.pdf) |
| [Hydra32 (ESP32-Deauther)](guides/hydra32.md) | DevKit V1 profile. Deauth is lab-only. | [PDF](pdf/hydra32.pdf) |
| [MCLite (MeshCore)](guides/mclite.md) | T-Watch Ultra or T-Deck Plus | [PDF](pdf/mclite.pdf) |
| [Meshtastic](guides/meshtastic.md) | Heltec images, node status and the Mesh inbox | [PDF](pdf/meshtastic.pdf) |
| [MinigotchiV3](guides/minigotchi-v3.md) | Source only. Look for the renamed ESP32 project. | [PDF](pdf/minigotchi-v3.pdf) |
| [OUI-Spy](guides/oui-spy.md) | Source only. What a vendor match can tell you. | [PDF](pdf/oui-spy.pdf) |
| [Quartermaster Node](guides/quartermaster-node.md) | First install, board health, survey plans and hubs | [PDF](pdf/quartermaster-node.pdf) |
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
| [RayHunter](guides/rayhunter.md) | Orbic service, recording state and report coverage | [PDF](pdf/rayhunter.pdf) |

### Raspberry Pi

| Guide | What to look for | Print |
|---|---|---|
| [Kali Linux ARM](guides/kali-arm.md) | ARM directory only. No single Pi image. | [PDF](pdf/kali-arm.pdf) |
| [Pwnagotchi](guides/pwnagotchi.md) | SD card images, the old catalog warning and readback | [PDF](pdf/pwnagotchi.pdf) |
| [RaspyJack](guides/raspyjack.md) | SD profile and Raspberry Pi OS installer limits | [PDF](pdf/raspyjack.pdf) |

### PC boot sticks

| Guide | What to look for | Print |
|---|---|---|
| [Arch Linux (USB)](guides/arch-usb.md) | Arch Linux installer for x86_64 | [PDF](pdf/arch-usb.pdf) |
| [Kali Linux (USB)](guides/kali-linux-usb.md) | Kali Linux (Live) for amd64 | [PDF](pdf/kali-linux-usb.pdf) |
| [Parrot OS Security (USB)](guides/parrot-usb.md) | Security amd64 ISO and the signed hash list | [PDF](pdf/parrot-usb.pdf) |
| [Tails OS (USB)](guides/tails-usb.md) | Tails and the erase question | [PDF](pdf/tails-usb.pdf) |

### Local files and incident reports

| Guide | What to look for | Print |
|---|---|---|
| [Custom / local .bin](guides/custom-local-bin.md) | Inspect a file and check placement before writing | [PDF](pdf/custom-local-bin.pdf) |
| [Jammer Detection](guides/jammer-detection.md) | Hunt > Incidents. Check a report after an outage. | [PDF](pdf/jammer-detection.pdf) |

### Workspace

| Guide | What to look for | Print |
|---|---|---|
| [Board warnings and STOP ALL](guides/board-warnings.md) | Pending stops, reconnect warnings and activity history | [PDF](pdf/board-warnings.pdf) |
| [Firmware and backups](guides/firmware.md) | Build choice, pre-flash backup, restore and queue | [PDF](pdf/firmware.pdf) |
| [Maps and offline tiles](guides/maps.md) | Compare a survey with a trail and check street coverage | [PDF](pdf/maps.pdf) |
| [Software radio](guides/radio.md) | Receiver checks, decoder jobs, audio and aircraft captures | [PDF](pdf/radio.pdf) |
| [Surveys and uploads](guides/surveys.md) | Record a drive, import logs and review file receipts | [PDF](pdf/surveys.pdf) |
| [Windows Setup](guides/windows-setup.md) | Optional components, installer upgrades and portable updates | [PDF](pdf/windows-setup.pdf) |
| [Wireless node records](guides/wireless-nodes.md) | What provisioning saves and why messages don't arrive | [PDF](pdf/wireless-nodes.pdf) |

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
