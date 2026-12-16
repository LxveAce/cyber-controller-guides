# GhostESP with or without a screen

This guide follows the development version for 2.1. Some controls shown here are missing in 2.0.1.

GhostESP-Revival maintains GhostESP. It runs on ESP32 boards and can report device information and wireless observations over serial. Cyber Controller uses the GhostESP-Revival release, so start there if you have an old bookmark for Ghost_ESP.

A screen is convenient in the field, but you can check the chip and read replies from a development board with just a USB cable. If you already have a working install, try **Check the first boot** before deciding to replace it.

## What to order

For a board that stays on the bench, compare the exact development board and flash capacity with the release notes. The profile lists a generic 4 MB ESP32, an 8 MB ESP32-S3 DevKitC-1 and 4 MB C5 and C6 DevKitC-1 boards. Check the module marking against the seller's description. Flash and PSRAM are different kinds of memory.

For a handheld, look for the **Cardputer** or **Cardputer ADV** marking. Both profile entries have an ESP32-S3 with an ST7789 screen. Neither the chip nor the screen name distinguishes the keyboard layouts. The profile also lists a 2.8-inch CYD with an ILI9341. A 2.4-inch panel needs its own matching build. Don't buy a StickC on the assumption that a Cardputer file will work.

An SD card is optional for the checks here. If you need file storage or a GPS fix, check the socket, receiver and build support before ordering extras. An NFC reader, infrared hardware and sub-GHz radio are separate from the ESP32's built-in radio. Check the exact chip for Bluetooth and Zigbee support too. For example, an ESP32-S2 has no Bluetooth hardware.

## Install from the release list

Keep a copy of your settings and card contents somewhere private. Fit any required antenna before power. Use a USB data cable and, if your board has separate USB sockets, identify the programming connector in its documentation.

1. Open **Device > Dashboard** and click **Scan Ports**. Find the board in **Devices**. Leave it free for flashing. If you have an idle connection, click **Disconnect**. Close a browser flasher or serial monitor that holds the port.
2. Under **Device > Firmware**, select that **Target Port**. Set **All categories**, search for **GhostESP** and open **No build chosen**.
3. Read the whole build label. In the release examples recorded by the profile, the standard Cardputer archive includes `ESP32-S3-Cardputer` and the ADV archive says `CardputerADV`. Check the current release before relying on an old filename. Cyber Controller handles the archive for this profile.
4. Look for the archive for your board. The installer expects `merged.bin` inside it. Leave **Profile setting** for this merged image. **App only** can't split it. For a local [backup](firmware.md) with remote access off, tick **Back up this board before flashing**. Click **Flash**. Review the port and firmware in the overwrite question. Keep the board connected once you accept. Follow **Flash output** through the final message.
5. If you see **Choose the build for your board, then press Flash**, the picker now contains the builds for the reported chip. Recheck the board name. If the release doesn't cover it, stop here.

## Check the first boot

On a display board, look for readable text and check that the controls respond. On a headless board, go straight to **Device > Dashboard**. Scan again after a reset if necessary. Native USB can return under another port name. Select it, click **Connect** and expand **Serial Terminal**.

Open **Operate > Console**. Choose the port under **Device** and check that **Commands** shows GhostESP. Use **Device / chip info** (`chipinfo`) and look for the board's reply in **Activity**. For fitted accessories, **SD card info** and **GPS status** let you check them separately. A GPS receiver can answer before it has a position fix.

During permitted lab work, **Hunt > Targets** shows the source port on reports from connected boards. Keep identifiers and location data private. **CONTROLLED-LAB-ONLY WARNING** applies to offensive commands. Deauth can disconnect clients. **Evil Portal** can collect whatever visitors type. Never use real credentials and work only in a controlled environment with explicit permission.

## If the board goes quiet

**No port.** Test the cable on another data device. Check the bridge chip before installing a driver. CP210x uses Silicon Labs and CH34x uses WCH. A native USB board may need neither. On Linux check access to the serial device and its owning group. Reconnect an idle board after correcting the driver or permissions.

**No answer before the write.** If the result says **Nothing was written**, compare **Download mode help** with the board's instructions. Where applicable, hold BOOT, tap RESET and release BOOT when the connection starts. If the transfer is unreliable, try a shorter cable and save a lower **Flash baud** under **Settings > Flash Defaults**.

**Blank screen or a restart loop.** Check the startup text at the documented serial rate, usually 115200 for this profile. A verified write can still leave the wrong panel dark. Recheck the display variant, power and actual flash size before changing firmware again. **Erase board** on the Dashboard clears the chip. Even **Detect CYD panel** replaces the current firmware with a probe. Don't erase the board just to test a display.

**Archive or verification error.** Save the release and error message. A download failure and a failed write need different remedies. If the app says **Write may have happened**, wait for the tool to finish and check the board's version before retrying. A fresh download can't tell you what was written last time.

GhostESP-Revival publishes GhostESP under GPL-3.0.

[GhostESP](https://github.com/GhostESP-Revival/GhostESP) | [ghost_esp.json](https://github.com/LxveAce/cyber-controller/blob/dev/src/config/profiles/ghost_esp.json)
