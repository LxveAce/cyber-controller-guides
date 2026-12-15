#!/usr/bin/env python3
"""Build the guide index from data/projects.json."""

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

    lines = [HEADER, f"## Find a project ({len(projects)} guides)", ""]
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
