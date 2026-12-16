# Credits

The [MIT license](LICENSE) covers these guides and the tools LxveAce wrote for them. Each project below keeps its own terms. Check the copy that came with your release, especially if you plan to share a firmware image.

## Tools behind the printed guides

Thanks to Manfred Stienstra, Yuri Takhteyev and the [Python-Markdown](https://github.com/Python-Markdown/markdown) team for the parser that turns the guides into HTML (BSD-3-Clause). Dirk Holtwick and the [xhtml2pdf](https://github.com/xhtml2pdf/xhtml2pdf) contributors made the renderer behind the PDFs in this repository (Apache-2.0).

The PDF builder can try other engines if that renderer isn't available.

| Project | What the builder uses | Credit | License |
| --- | --- | --- | --- |
| [WeasyPrint](https://github.com/Kozea/WeasyPrint) | HTML rendering | Simon Sapin and contributors | BSD-3-Clause |
| [Pandoc](https://github.com/jgm/pandoc) | Markdown conversion | John MacFarlane and contributors | GPL-2.0-or-later |
| [ReportLab](https://www.reportlab.com/) | Plain text layout | Andy Robinson, Robin Becker, the ReportLab team and community | BSD-3-Clause |

The connection drawings use [Pillow](https://github.com/python-pillow/Pillow) by Jeffrey A. Clark and contributors. Pillow builds on PIL by Fredrik Lundh, Secret Labs AB and contributors. Both carry the PIL license (MIT-CMU).

Thanks to Holger Krekel and the [pytest](https://github.com/pytest-dev/pytest) contributors for the test runner. The checks on GitHub use [checkout](https://github.com/actions/checkout) and [setup-python](https://github.com/actions/setup-python) by GitHub and contributors. All three use the MIT license.

## Projects in the guides

The board names and page labels follow [Cyber Controller](https://github.com/LxveAce/cyber-controller) by LxveAce (MIT). The names below match the ones readers see in the guides, even when an upstream repository has changed names. The links in each guide point to its sources.

| Project | Author or project team | Published license or source note |
| --- | --- | --- |
| ESP32 AirTag Scanner and its CYD fork | MatthewKuKanich and hevnsnt, respectively | No license confirmed for either repository. |
| ESP32 Bit Pirate | geo-tp | MIT |
| BlueJammer-V2 | EmenstaNougat | Closed source. The project reserves all rights. |
| Bruce | BruceDevices, Pr3y and contributors | AGPL-3.0 |
| Chasing Your Tail NG | ArgeliusLabs, with @matt0177 named in the license | MIT |
| ESP32-DIV | CiferTech | MIT |
| Flock-You, OUI-Spy, OUI-Spy Unified Blue and Sky-Spy | Colonel Panic (colonelpanichacks) | MIT. The [OpenDroneID core C library](https://github.com/opendroneid/opendroneid-core-c) has its own Apache-2.0 license. |
| GhostESP | GhostESP-Revival | GPL-3.0 |
| HaleHound-CYD | Jesse C. Hale | Proprietary. The license also credits CiferTech's original ESP32-DIV under MIT. |
| Hydra32 (ESP32-Deauther) | SameerAlSahab | GPL-3.0. The old project link now leads to Hydra-ESP. |
| ESP32 Marauder | Just Call Me Koko (justcallmekoko) | [MIT license](https://github.com/justcallmekoko/ESP32Marauder/blob/master/LICENSE) |
| MCLite and its parent project MeshCore | laserir and the MCLite contributors, Scott Powell and the MeshCore contributors | MIT for both |
| Meshtastic firmware | Meshtastic project | GPL-3.0 |
| Minigotchi ESP32 | dj1ch | GPL-3.0 |
| T-REX | Abdallah Natsheh | AGPL-3.0. The old project link now leads to AL-ANQA-FIRMWARE. |
| BW16 distribution site | vampel, with nnlxix named in the license | MIT for the site repository. Check the terms for each binary separately. |
| RTL8720dn-Deauther | tesa-klebeband | GPL-3.0 |
| Momentum, Unleashed and qFlipper | Next-Flip, DarkFlippers and Flipper Devices, respectively | GPL-3.0 for each |
| RayHunter | Electronic Frontier Foundation | GPL-3.0 |
| Pwnagotchi and the fork in the catalog | evilsocket and jayofelony, respectively | Both repositories carry the GPL-3.0 text. |
| RaspyJack | 7h30th3r0n3 | MIT |
| Quartermaster | Valleytech Custom Solutions | [The project](https://github.com/valleytechsolutions/Quartermaster/blob/main/docs/guide/license.md) lists GPL-3.0 from 1.2.2 onward and MIT for earlier versions. |
| Evil-M5Project | 7h30th3r0n3 | MIT. The earlier M5 examples also credit RedneckNetrunner. |

The guides also refer to esptool by Espressif Systems, Kismet by the Kismet Wireless project and `rtl_433` by merbanan and contributors. Each project publishes the GPL version 2 text.

The operating system guides cover Arch Linux from the Arch Linux project, Kali Linux from OffSec, Parrot OS from the Parrot project and Tails from the Tails project. Each distribution includes packages with their own licenses.
