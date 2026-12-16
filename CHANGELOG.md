# Guide changes

## [Unreleased]

[Start here](docs/start-here.md) now gives you separate instructions for connecting a board and replacing its firmware. If setup stops, the [troubleshooting page](docs/setup-troubleshooting.md) includes a report you can share once you've removed private details.

- Use the [guide index](README.md) to find the right page or see why an entry is unavailable. You can repeat the profile count with the command in [Coverage](COVERAGE.md).
- The firmware guides take you from choosing a board through first boot and recovery. The Marauder guide explains how to check a console reply. The local file guide shows how to tell a complete image from an update.
- Both Flipper guides explain which files live on the SD card.
- The RayHunter guide points to the Orbic card.
- The [Windows setup guide](guides/windows-setup.md) explains how to choose optional components and upgrade with the installer. Look near the top of each guide for differences from 2.0.1.
- [Firmware and backups](guides/firmware.md) explains how to pick a write mode and keep a copy of the board's contents. It also explains what the queue remembers. For a pending stop, see [Board warnings](guides/board-warnings.md) and its section on activity history.
- [Quartermaster](guides/quartermaster-node.md), [wireless node records](guides/wireless-nodes.md) and [Meshtastic](guides/meshtastic.md) have separate setup and status checks.
- [Software radio](guides/radio.md) explains how to check the receiver and review recordings. [Drive](guides/surveys.md) explains which logs stay local and what you can share. [Map](guides/maps.md) shows how to check street coverage before going offline.
- The PC guides, including [Parrot OS Security](guides/parrot-usb.md), explain how to review an image and check the readback. The Pi guides explain why the SD card panel and firmware catalog can show different entries.
- The outage guide explains what a match in an AntiHunter incident report can tell you.
- In print, headings stay on the same page as the start of the section. Tests check profile links and local references.

## 2026-07-01

The first set included 30 hardware guides with PDFs and connection drawings. It covered firmware, OS images and defensive jammer detection. It also included BlueJammer study notes and the [acceptable use notice](DISCLAIMER.md).

That set came with a README generator and a PDF builder that tries xhtml2pdf before the fallback engines. CI checked for missing files and changes to the index.
