# Guide changes

## [Unreleased]

- [Start here](docs/start-here.md) separates connecting a board from changing its firmware. The [setup checks](docs/setup-troubleshooting.md) include a report you can share after removing private details.
- The [guide index](README.md) shows which page to use and explains unavailable entries. [Coverage](COVERAGE.md) includes the command for counting profiles.
- Firmware guides cover hardware choices, first boot and recovery. The Marauder guide shows how to check a reply in the console. The local file guide explains how to tell a complete image from an update.
- The Flipper guides cover SD resources. RayHunter uses the Orbic card.
- PC boot guides follow the command into the terminal. Raspberry Pi guides explain why you won't find an SD writer on the page.
- The outage guide uses an AntiHunter incident report and explains the limits of a match.
- Printed guides keep headings with the text that follows. Tests check profile links and local references.

## 2026-07-01

The first set included 30 hardware guides with PDFs and connection drawings. It covered firmware, OS images and defensive jammer detection. It also included BlueJammer study notes and the [acceptable use notice](DISCLAIMER.md).

The repository included a PDF builder using xhtml2pdf with fallback engines, a README generator and CI checks for missing files and index changes.
