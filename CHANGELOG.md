# Guide changes

## [Unreleased]

- [Start here](docs/start-here.md) separates connecting a board from changing its firmware. The [setup checks](docs/setup-troubleshooting.md) include a report you can share after removing private details.
- Use the [guide index](README.md) to find the right page or see why an entry is unavailable. You can repeat the profile count with the command in [Coverage](COVERAGE.md).
- Firmware guides cover hardware choices, first boot and recovery. The Marauder guide shows how to check a reply in the console. The local file guide explains how to tell a complete image from an update.
- The Flipper guides cover SD resources. RayHunter uses the Orbic card.
- The [Windows setup guide](guides/windows-setup.md) explains how to choose optional components and upgrade with the installer. Look near the top of each guide for differences from 2.0.1.
- [Firmware and backups](guides/firmware.md) covers write modes, saved copies and the queue. [Board warnings](guides/board-warnings.md) explains pending stops and activity history.
- [Quartermaster](guides/quartermaster-node.md), [wireless node records](guides/wireless-nodes.md) and [Meshtastic](guides/meshtastic.md) have separate setup and status checks.
- [Software radio](guides/radio.md) covers receiver checks and recordings. [Drive](guides/surveys.md) and [Map](guides/maps.md) cover local logs, sharing and offline street maps.
- PC boot guides cover image review and readback, including [Parrot OS Security](guides/parrot-usb.md). The Pi guides distinguish the SD card panel from the firmware catalog.
- The outage guide uses an AntiHunter incident report and explains the limits of a match.
- In print, headings stay on the same page as the start of the section. Tests check profile links and local references.

## 2026-07-01

The first set included 30 hardware guides with PDFs and connection drawings. It covered firmware, OS images and defensive jammer detection. It also included BlueJammer study notes and the [acceptable use notice](DISCLAIMER.md).

That set came with a README generator and a PDF builder that tries xhtml2pdf before the fallback engines. CI checked for missing files and changes to the index.
