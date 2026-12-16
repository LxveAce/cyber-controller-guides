# Guide changes

## [Unreleased]

- [Start here](docs/start-here.md) separates connecting a board from changing its firmware. The [setup checks](docs/setup-troubleshooting.md) include a report you can share after removing private details.
- The [guide index](README.md) shows which page to use and explains unavailable entries. [Coverage](COVERAGE.md) includes the command for counting profiles.
- Firmware guides cover hardware choices, first boot and recovery. The Marauder guide shows how to check a reply in the console. The local file guide explains how to tell a complete image from an update.
- The Flipper guides cover SD resources. RayHunter uses the Orbic card.
- The [Windows setup guide](guides/windows-setup.md) covers optional components and installer upgrades. Each guide marks the differences from 2.0.1 near the top.
- [Firmware and backups](guides/firmware.md) covers write modes, saved copies and the queue. [Board warnings](guides/board-warnings.md) explains pending stops and activity history.
- [Quartermaster](guides/quartermaster-node.md), [wireless node records](guides/wireless-nodes.md) and [Meshtastic](guides/meshtastic.md) have separate setup and status checks.
- [Software radio](guides/radio.md) covers receiver checks and recordings. [Drive](guides/surveys.md) and [Map](guides/maps.md) cover local logs, sharing and offline street maps.
- PC boot guides cover image review and readback, including [Parrot OS Security](guides/parrot-usb.md). The Pi guides distinguish the SD card panel from the firmware catalog.
- The outage guide uses an AntiHunter incident report and explains the limits of a match.
- Printed guides keep headings with the text that follows. Tests check profile links and local references.

## 2026-07-01

The first set included 30 hardware guides with PDFs and connection drawings. It covered firmware, OS images and defensive jammer detection. It also included BlueJammer study notes and the [acceptable use notice](DISCLAIMER.md).

The repository included a PDF builder using xhtml2pdf with fallback engines, a README generator and CI checks for missing files and index changes.
