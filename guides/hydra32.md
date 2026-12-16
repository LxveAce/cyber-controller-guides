# Check a Hydra32 installation on an ESP32 DevKit

This guide follows the development version for 2.1. Some controls shown here are missing in 2.0.1.

Hydra32 is SameerAlSahab's ESP32-Deauther firmware. Cyber Controller has a release profile for it. The program running on the board has its own interface, which explains why you won't find a Hydra32 dashboard next to the firmware listing.

**CONTROLLED-LAB-ONLY WARNING**

Deauthentication interrupts other people's Wi-Fi connections. Keep the board out of service unless you're in a lawful, controlled lab with explicit permission for the network and its clients. Don't assume a secondhand board has its factory settings or will start quietly.

## Check the DevKit before you blame the image

The profile names an **ESP32 DevKit V1** with **4 MB of flash**. Look at the metal module marking and check the manufacturer's specifications for the exact revision. A board advertised as an ESP32-S3 or C3 has a different processor. Matching the shape of the connectors won't make a classic ESP32 binary compatible.

If you're choosing a replacement, check the USB bridge and make sure the seller specifies flash capacity separately from RAM. A display in a sales photo doesn't establish that the firmware supports the panel or that the board comes with one. You don't need an OLED to read the host's installation log.

Before changing a board, keep a private copy of any configuration you can export and the version that produced it. A complete image can replace stored files as well as the application. The pre-flash backup is optional. A copy with estimated capacity can be incomplete.

## What the firmware row tells you

Open **Device > Firmware**, set the category to **All categories** and search for **Hydra32**. The matching row says **Hydra32 (ESP32-Deauther)**. If you're comparing the result with an old release page, this profile points at a specific release. A newer download with a similar name may be a different file.

The release separates the application from the bootloader, partition table and filesystem. That matters when you're reading **Flash output**. A message about `storage.bin` concerns the files kept alongside the program. A successful application download doesn't say the storage image arrived intact.

If the app reports a SHA-256 mismatch, note the exact filename and release. Stop there. A different cable won't fix a downloaded file. Keep the publisher's version and the profile version together in your report instead of substituting an image from another build.

## If the board was already in service

**Device > Dashboard** lists serial ports. On an authorized bench, **Scan Ports** lets you check whether the computer sees the USB interface. A new entry establishes that the computer found a port. Look for a recognizable startup message or version from the board itself before deciding which firmware it runs.

**Capabilities** lists **Profile only**. Cyber Controller doesn't define a Hydra32 command set in **Operate > Console**. You can check an existing session's **Serial Terminal** for errors. The profile's flash transfer speed isn't evidence of the rate the installed program uses for messages. Use that release's documented monitor speed.

If a previously working local page is blank, check that you're still on the expected private connection. A phone can switch networks when one has no internet service. Confirm the address from your own device documentation before entering private details. A page failing to load doesn't by itself prove that the board needs another write.

## Pick the next check from the error

**No port or access denied.** Try a known USB data cable and check the bridge marking. CP2102 boards use Silicon Labs' CP210x driver and CH340 boards use WCH's driver. If the port exists, check for an idle program holding it or a missing device permission.

**Nothing was written.** Read the preceding reason. A chip mismatch calls for checking the board identity. A board that didn't answer leaves the chip unknown. Those are different findings.

**Restart loop or missing files.** Compare the actual flash size with the required capacity. Save the first startup error and any storage error. A blank optional display may be a separate power or compatibility issue. Power down before inspecting connections. Don't erase the board as a diagnostic shortcut.

**Write may have happened.** Keep the cable in place until the tool has finished. Treat the installed version as unknown until you can check it. For recovery, use the board maker's documented procedure for a known, trusted installation.

SameerAlSahab publishes ESP32-Deauther under GPL-3.0.

[Hydra32 by SameerAlSahab](https://github.com/SameerAlSahab/ESP32-Deauther) | [hydra32.json](https://github.com/LxveAce/cyber-controller/blob/dev/src/config/profiles/hydra32.json)
