# ESP32-DIV on a classic ESP32 or an S3

This guide follows the development version for 2.1. Some controls shown here are missing in 2.0.1.

CiferTech's ESP32-DIV is a handheld tool for Wi-Fi and Bluetooth testing. The stock firmware uses the controls on the device. Cyber Controller can install a release and show serial output, but you can have a working DIV with very little in the terminal.

## Match the hardware before the version

The v1 and v2 markers in the build names refer to hardware. If you're comparing a kit with an assembled unit, ask for the processor marking and the board revision. Check which display and radio modules the seller includes. You can end up with the same processor on two boards that use different pins for the screen.

The [ESP32-DIV profile](https://github.com/LxveAce/cyber-controller/blob/dev/src/config/profiles/esp32_div.json) has three entries in its board list.

- **CYD** uses a classic ESP32. The profile lists 4 MB of flash. Look for `cyd` in the build name.
- **DIV v1** also uses a classic ESP32 with 4 MB in the profile. Look for `-v1-`. The CYD file is a different choice.
- **DIV v2** uses an ESP32-S3. The profile lists 8 MB. Look for `-v2-` in the release filename.

If you're building a unit, use the [CiferTech hardware notes](https://github.com/cifertech/ESP32-DIV/wiki) for the revision printed on the board. Don't transfer a wiring diagram from a different version. With power off, check the display connection and the fit of any add-on board. Check the supply rating and attach the correct antenna for each fitted radio before power. Copy anything you need from the microSD card and save the existing settings before changing firmware.

## Follow the file names through the install

1. Connect the assembled board with a USB data cable. In **Device > Dashboard**, use **Scan Ports** if the port is missing. Select the board and click **Disconnect** if it already has a serial session.
2. Close other serial tools. In **Device > Firmware**, select the board under **Target Port**. Enter **ESP32-DIV** in **Search firmware**.
3. Open **No build chosen**. Compare the name with your hardware and [CiferTech's release](https://github.com/cifertech/ESP32-DIV/releases). If the picker gives you two classic ESP32 choices, the chip check has done all it can. You need to settle CYD versus v1.
4. Review the [write mode and backup](firmware.md). For an individual write on this computer with remote access off, you can select **Back up this board before flashing**. Click **Flash**. Confirm the overwrite only when the firmware and port match. Watch **Flash output** and leave the board connected until you see a final result.

The release file contains the application. For a full install Cyber Controller also fetches a bootloader and partition table for the chip, plus a file named `boot_app0.bin`. If the log names a file under `tools/esp32s3` or `tools/esp32`, that can be part of the same install. Save the exact filename if a download fails. Don't treat the application as a complete image.

## Check the controls after startup

Look for a stable display and try the normal menu controls. A verified write tells you the data reached flash. It can't check screen orientation or a button. If a menu is unreadable, go back to the board marking before assuming the screen needs repair.

To read any status lines, select the port on the Dashboard and click **Connect**. Expand **Serial Terminal** and check which port is in the heading. You can also open **Terminal** for a separate view per connected device. Stock DIV uses touch or buttons. The **Outside the firmware catalog** note says the serial fork hasn't shipped. Don't expect the stock board to copy everything on screen into **Hunt > Targets**.

Keep offensive functions within a lawful, authorized test. **Deauth** can disconnect clients. A **captive portal** can collect private input, and **replay** sends a signal again. Respect the **CONTROLLED-LAB-ONLY WARNING**. Jamming can disrupt other people's equipment. Heed the **ILLEGAL TRANSMISSION WARNING** and never transmit interference. Check local rules even for passive reception. **Disconnect** releases the serial connection. Check the handheld itself to make sure any activity has ended.

## Read a saved survey

To see a saved ESP32-DIV CSV, open **Drive > Files > Open a wardrive log**. Enter the **Full local file path** on the computer running the app and choose **Open log**. Review any rejected rows before looking at **Map > Layers**. A blank spot on the map may be a row without a usable fix.

## If the screen stays dark

**No port in the operating system.** Try another data cable at a direct USB socket. Check the USB bridge before choosing a CP210x or CH340 driver. A native USB board can present a new port after reset. On Linux, check your account's access to the serial device.

**The port is visible but the board won't answer.** Close any browser flasher or serial monitor. Open **Download mode help**. Where the buttons are fitted, hold BOOT, tap EN or RST once and release BOOT when the board connects. If you set a faster write speed earlier, try **115200** under **Settings > Flash Defaults** and click **Save Settings**.

**The device restarts or the display has the wrong colors.** Check the build and actual flash size again. If the app says **Write may have happened**, check what boots before another attempt. Once powered down, inspect the display connection. If the screen works but touch is off, check the calibration instructions for that exact release.

**Only an add-on or the card fails.** Power down before reseating anything. Compare the connector alignment and power needs with the hardware notes. Check that a computer can read the card before changing its format. A missing file on the card is a poor reason to erase the board.

[ESP32-DIV by CiferTech](https://github.com/cifertech/ESP32-DIV) uses the MIT license.
