# Which projects have guides?

The [index](README.md) lists 39 printable guides. There are 27 for firmware profiles, including Quartermaster Node. Four use the separate PC image catalog for Arch, Kali Live, Parrot OS Security and Tails. The other eight explain tasks in the workspace, including incident reports. The count leaves out the three setup and support pages in `docs/`.

The [profile folder](https://github.com/LxveAce/cyber-controller/tree/dev/src/config/profiles) at `98041fbb` contains 53 JSON files. Each file counts once, even if the app marks its row unavailable. One profile can list several boards, and the same board can appear in several profiles. The count tells you what's in the 2.1 development source. It doesn't tell you which boards work or what's available in 2.0.1.

To repeat the count, run this in the guides checkout. Pass the path to your Cyber Controller checkout in place of `../cyber-controller`.

```sh
python - ../cyber-controller <<'PY'
import json
import sys
from pathlib import Path

folder = Path(sys.argv[1]) / "src/config/profiles"
profiles = {p.name for p in folder.glob("*.json")}
guides = {p.stem for p in Path("guides").glob("*.md")}
projects = json.loads(Path("data/projects.json").read_text(encoding="utf-8"))
covered = {p["profile"] for p in projects if p["slug"] in guides} & profiles
print(len(profiles), "profiles,", len(covered), "covered,", len(guides), "guides")
print(sum(p["profile"] == "(os_catalog)" for p in projects), "PC image guides")
print(sum(p["profile"] == "(none)" for p in projects), "workspace guides")
print(*sorted(profiles - covered), sep="\n")
PY
```

## Profiles without a guide

The warning column copies the profile's `danger` field. A blank cell gives no assurance of safe operation. Keep offensive work in a lawful, authorized lab. Treat jammers as study only. Never transmit interference. See the [safety notice](DISCLAIMER.md).

| Profile | Upstream project | Warning |
|---|---|---|
| `ble_collector.json` | [tobozo/ESP32-BLECollector](https://github.com/tobozo/ESP32-BLECollector) |  |
| `bluestress.json` | [LxveAce/BlueStress](https://github.com/LxveAce/BlueStress) | illegal-tx |
| `catsniffer.json` | [ElectronicCats/CatSniffer-Firmware](https://github.com/ElectronicCats/CatSniffer-Firmware) |  |
| `drone_mesh_mapper.json` | [colonelpanichacks/drone-mesh-mapper](https://github.com/colonelpanichacks/drone-mesh-mapper) |  |
| `esp32_wardriver.json` | [justcallmekoko/ESP32DualBandWardriver](https://github.com/justcallmekoko/ESP32DualBandWardriver) |  |
| `esp32_wifi_pentest.json` | [risinek/esp32-wifi-penetration-tool](https://github.com/risinek/esp32-wifi-penetration-tool) |  |
| `esp8266_deauther.json` | [SpacehuhnTech/esp8266_deauther](https://github.com/SpacehuhnTech/esp8266_deauther) |  |
| `esp_at.json` | [espressif/esp-at](https://github.com/espressif/esp-at) |  |
| `flipper_roguemaster.json` | [RogueMaster/flipperzero-firmware-wPlugins](https://github.com/RogueMaster/flipperzero-firmware-wPlugins) |  |
| `lxveos.json` | [LxveAce/lxveos](https://github.com/LxveAce/lxveos) |  |
| `m5gotchi.json` | [Devsur11/M5Gotchi](https://github.com/Devsur11/M5Gotchi) |  |
| `m5launcher.json` | [bmorcelli/Launcher](https://github.com/bmorcelli/Launcher) |  |
| `m5stick_nemo.json` | [n0xa/m5stick-nemo](https://github.com/n0xa/m5stick-nemo) |  |
| `mayhem.json` | [portapack-mayhem/mayhem-firmware](https://github.com/portapack-mayhem/mayhem-firmware) | illegal-tx |
| `meshcore.json` | [meshcore-dev/MeshCore](https://github.com/meshcore-dev/MeshCore) |  |
| `nautilus.json` | [n0xa/Nautilus-Firmware](https://github.com/n0xa/Nautilus-Firmware) |  |
| `nrf802154_sniffer.json` | [nordicsemi/nRF-Sniffer-for-802.15.4](https://github.com/nordicsemi/nRF-Sniffer-for-802.15.4) |  |
| `nrf_bluenullifier2.json` | [wirebits/nrfBlueNullifier](https://github.com/wirebits/nrfBlueNullifier) | illegal-tx |
| `porkchop.json` | [0ct0sec/M5PORKCHOP](https://github.com/0ct0sec/M5PORKCHOP) |  |
| `poseidon.json` | [GeneralDussDuss/poseidon](https://github.com/GeneralDussDuss/poseidon) | illegal-tx |
| `rnode.json` | [markqvist/RNode_Firmware](https://github.com/markqvist/RNode_Firmware) |  |
| `rnode_nrf.json` | [markqvist/RNode_Firmware](https://github.com/markqvist/RNode_Firmware) |  |
| `sniffle.json` | [nccgroup/Sniffle](https://github.com/nccgroup/Sniffle) | lab-only |
| `whad_butterfly.json` | [whad-team/butterfly](https://github.com/whad-team/butterfly) | lab-only |
| `wifi_duck.json` | [SpacehuhnTech/WiFiDuck](https://github.com/SpacehuhnTech/WiFiDuck) |  |
| `zstack_coordinator.json` | [Koenkk/Z-Stack-firmware](https://github.com/Koenkk/Z-Stack-firmware) |  |

Check the [evidence limits](docs/support-levels.md) before relying on a profile. To add a guide, follow [Contributing](CONTRIBUTING.md).
