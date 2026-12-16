# Finding MinigotchiV3

This guide follows the development version for 2.1. Some controls shown here are missing in 2.0.1.

Minigotchi is dj1ch's Pwnagotchi-inspired firmware for a microcontroller. It can collect Wi-Fi handshake data. If you have an old board or an unfamiliar build, read its notes before connecting power. A USB cable can start the firmware as soon as you plug it in.

**Deauth can disconnect nearby clients.** Don't assume an existing installation starts in a passive mode. Keep unknown boards unpowered outside an authorized, controlled lab. Use only equipment you have explicit written permission to test, and check local radio rules. Treat any captured traffic as private.

## Which Minigotchi do you have?

The name printed in Cyber Controller is **MinigotchiV3**. The project moved to [dj1ch/minigotchi-ESP32](https://github.com/dj1ch/minigotchi-ESP32). If a bookmark to the old V3 project fails, check the name before spending time on your connection. The ESP8266 version is a separate project.

Check the processor on the module, then compare it with the [Cyber Controller profile](https://github.com/LxveAce/cyber-controller/blob/dev/src/config/profiles/minigotchi.json).

- **ESP32 Dual-Core Generic** describes a dual-core ESP32 with 4 MB of flash. Some parts sold under the ESP32 name have a single core. Check the exact part number.
- **M5Cardputer (ESP32-S3)** describes a keyboard board with 8 MB of flash. An image for the original ESP32 doesn't become a Cardputer build because both boards have two cores.

If you want a display, check the board revision and display controller together. A listing for an OLED of the right size doesn't establish which driver or wiring it needs. For a board that already has a screen, check that the software specifically names that board. Cyber Controller doesn't offer a display selector for this profile.

## Why there's no download

You can check the catalog with the board unplugged.

1. Open **Device > Firmware** and set the category to **All categories**.
2. Type **MinigotchiV3** without a space or hyphen. Search matches the display name, so the project name with ESP32 on the end may give you no result.
3. Look under **Not available from this workspace**. The row says the project publishes source code only. There's no **Flash** button beside the name.

The profile describes a source archive. A blank board can't boot from it. Changing **Target Port** or **Flash baud** won't add a download. The separate **Your firmware files** panel can inspect a binary. It can't build a source archive. **Capabilities** lists **Profile only** for Minigotchi.

If the board already works, keep the original build information and a private copy of any settings you need. Before replacing anything, make sure you know how to restore it. A full erase can cost you those settings without fixing an incompatible display.

## Checking a board that's already in the lab

For an existing authorized setup, **Device > Dashboard** shows serial ports under **Devices**. **Scan Ports** refreshes that list. If the operating system can't see the port, check that the cable carries data. For boards with a USB bridge, identify the chip before choosing a CP210x or CH340 driver. On Linux, check your account's access to the serial port.

If another monitor is using the port, close it before clicking **Connect**. Expand **Serial Terminal** and compare the port in the heading with the board you selected. Readable startup text tells you the board is talking. The profile doesn't provide a Minigotchi command menu or a reader that turns its messages into entries in **Hunt > Targets**.

For garbled text, check **Settings > Serial Defaults > Default baud** against the installed build. The profile lists 115200. **Save Settings** applies the choice for the next connection. If a startup message keeps repeating, check power and the processor requirements before blaming the screen.

A blank display doesn't tell you whether the radio is quiet. Neither does closing the terminal. **Disconnect** releases the serial port, and a board with another power source may keep running. If you can't establish what the board does, stop and remove power.

The earlier guide credits dj1ch and lists GPL-3.0. Check the license in the renamed project before distributing a build.
