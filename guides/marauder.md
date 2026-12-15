# Set up ESP32 Marauder

JustCallMeKoko's Marauder runs on the board. Cyber Controller can install a matching build, read its serial output and put the board's reports in a shared list. If Marauder already starts on your board, go straight to **Read the board's reply**. You don't need a fresh install to connect.

## Which board is on your bench?

If you're buying a board, ask for a picture of the printing on the back as well as the front. A seller may use the same photo of a yellow touchscreen for several different boards.

- For a CYD, check the screen size and the controller. The profile pairs the 2.4-inch Guition with ST7789, the 2.8-inch with ILI9341 and the 3.5-inch with ST7796. Count the USB connectors on the 2.8-inch version. The release labels distinguish the regular build from **CYD 2.8" (2-USB)**.
- A bare ESP32 development board can run without a display. Look for an exact match to the no-display build before you buy. A board with an external SPI screen needs a build that uses its wiring.
- On M5 hardware, distinguish Cardputer from Cardputer ADV and StickC Plus from Plus2. The Plus2 uses a classic ESP32. The Cardputers use S3 chips.
- For a Flipper add-on, check the module itself. The WiFi Dev Board uses an S2 and the MultiBoard S3 uses an S3. You're changing the add-on's firmware. Leave the Flipper's own firmware alone.
- For an official board or Mini, match the printed generation. Don't count on a full install to a blank C5 or C6 just because you see a release for it.

A microSD card is useful for builds that save files, but you don't need one to read a serial reply. Check the slot and supported card format first. The same goes for a GPS receiver. A GPS menu can't supply a position without compatible hardware. If your board requires an external antenna, fit the correct one before power.

## Find the port before you write

Save anything you want to keep using the existing firmware's backup procedure. Keep your copy private. There is no automatic safety copy on the Firmware page.

Open **Device > Dashboard** and look at **Devices** before you plug the board in. Connect it with a USB data cable and click **Scan Ports**. Note which port appeared. You can leave it disconnected in the app while you flash. If a serial monitor has that port, wait until it is idle and close it.

No new port? A power LED only proves that the cable carries power. Try a known data cable directly on the computer. Check Device Manager on Windows or the USB and serial device lists on your system. A CP210x bridge takes the Silicon Labs driver and a CH340 takes the WCH driver. A native USB connector can work without either. On Linux, check the group that owns the serial device, often `dialout`, and sign in again after an access change.

## Choose the build and follow the write

1. Open **Device > Firmware**, select **Target Port** and check the port printed below the list.
2. Search for **ESP32 Marauder**. Open **No build chosen** to load the release choices. Check the hardware label beside the build name. If the list reports a release error, save that message before changing anything.
3. Click **Flash**. Recheck the firmware and port in the question before you accept. The write can erase settings and you can't undo it midway.
4. Read **Flash output**. Cyber Controller asks the chip what it is. When several builds fit, **Choose the build for your board, then press Flash** returns you to a shorter list. You still have to match the display. Select the correct build and review the question again.
5. Keep the cable connected through the final result. Marauder's application file needs matching boot and partition files. Cyber Controller gets these separately from upstream. A missing support file is a reason to stop, even if the application downloaded.

## Read the board's reply

A display build should show a usable interface once it starts. On a headless board use **Device > Dashboard**, select the port again and click **Connect**. Expand **Serial Terminal**. Native USB can come back on a different port after reset, so scan again if necessary.

If you see **Connected. Not identified yet.**, check the serial text before doing anything else. **Identify** sends commands. At a Dead Man's Switch prompt those can count as failed password attempts. Don't send commands at a locked board or answer a request to erase it.

In **Operate > Console**, pick the port under **Device**. If **Commands** shows Marauder, use **Show firmware info** (`info`) and look for the firmware reply in **Activity**. A command echoed back by itself doesn't confirm the version. Try **Show help text** to see which commands the installed build understands. A button can refer to a feature missing from an older release.

If the reply is garbled, check the monitor rate. The profile lists 115200. For a build that expects that speed, disconnect the idle session, select 115200 under **Settings > Serial Defaults > Default baud**, click **Save Settings** and reconnect. Changing **Flash baud** won't fix unreadable text in the terminal.

You can review reports from an authorized lab session in **Hunt > Targets**. Check the source port to distinguish reports from different boards. Client rows can refer to an access point. Probe requests and deauthentication frames don't count as extra access points. Keep addresses and capture files private.

**CONTROLLED-LAB-ONLY WARNING** applies to offensive functions. Deauth disconnects clients, beacon spam sends unwanted announcements and **Evil Portal** can collect private input. Use only equipment and networks you have explicit permission to test. Never use real credentials. Check local rules even for passive collection. Disconnecting a serial session doesn't establish that the board has stopped transmitting.

## When the result looks wrong

**Failed to connect.** If the final message says **Nothing was written**, check **Download mode help**. On a board with BOOT and EN, hold BOOT, tap EN or RST, and keep BOOT down until the tool connects on the next attempt. Then release it. Follow the board maker's procedure if its controls differ.

**Blank screen after a verified write.** If serial replies look right, compare the display controller and USB layout with the build you chose. Correct any mismatch before repeating the write.

**Repeated resets.** Power down before removing optional hardware. Check the supply and record the first startup error. Compare the actual flash capacity with the selected release. A full erase destroys saved data. There's no separate **Erase Flash** button here. Follow the maker's recovery instructions only once you know which image restores the board and what you can afford to lose.

**A download failed.** Keep the filename and the release shown in the log. If the app couldn't look up the release, check the connection and any message about a request limit. If it found the application but couldn't get a boot file, changing the port won't fix the missing file. Compare the project release with the [Marauder profile](https://github.com/LxveAce/cyber-controller/blob/dev/src/config/profiles/marauder.json) before trying again.

## Was the write verified?

Wait for the tool to finish. **Flashed** reports a write. **Flashed and verified** also confirms verification of the written regions. There isn't a separate verification checkbox on this page.

If you see **Write may have happened**, keep the log and check which version starts. Don't count a timeout as proof that the old firmware is intact. A reboot warning at the very end of a native USB write deserves a close look. If the log says the write completed but the tool couldn't restart the board, use the board's normal reset once the tool is finished. Read the startup message before considering another write.

If verification itself failed and the connection was unstable, try a shorter data cable directly on the computer. For a subsequent attempt, **Settings > Flash Defaults > Flash baud** lets you save a lower rate such as 115200. If verification keeps failing at the same address with a stable connection, stop. Include the address, board revision and build name when you ask for help.

JustCallMeKoko maintains ESP32 Marauder. Earlier guides cite GPL-3.0. Check the release license before redistributing.

[ESP32 Marauder](https://github.com/justcallmekoko/ESP32Marauder) | [marauder.json](https://github.com/LxveAce/cyber-controller/blob/dev/src/config/profiles/marauder.json)
