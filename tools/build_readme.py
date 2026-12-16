#!/usr/bin/env python3
"""Regenerate README.md from data/projects.json. Hand edits to the index won't survive."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "projects.json"
README = ROOT / "README.md"

HEADER = """# Cyber Controller guides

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
"""

FOOTER = """## About these guides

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
"""


def render() -> str:
    projects = json.loads(DATA.read_text(encoding="utf-8"))
    groups: dict[str, list[dict]] = {}
    for project in projects:
        groups.setdefault(project["group"], []).append(project)

    lines = [HEADER, f"## Guide index ({len(projects)} guides)", ""]
    for group, entries in groups.items():
        lines.extend([f"### {group}", "", "| Guide | What to look for | Print |", "|---|---|---|"])
        for entry in sorted(entries, key=lambda item: item["name"].casefold()):
            slug = entry["slug"]
            guide = f'[{entry["name"]}](guides/{slug}.md)'
            lines.append(f'| {guide} | {entry["workspace"]} | [PDF](pdf/{slug}.pdf) |')
        lines.append("")
    lines.append(FOOTER)
    return "\n".join(lines)


def main() -> int:
    README.write_text(render(), encoding="utf-8", newline="\n")
    print(f"wrote {README}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
