# AirTag Scanner on a CYD or a generic ESP32

This guide follows the development version for 2.1. Some controls shown here are missing in 2.0.1.

You can check your own belongings with MatthewKuKanich's ESP32 AirTag Scanner. It looks for Bluetooth Low Energy advertisements from AirTags and other Find My trackers. If your board has a yellow case and a touchscreen, there's a separate build for that screen. Check the display before you spend time on the USB connection.

## Can I install it from Cyber Controller?

You can check without plugging the board in.

1. Open **Device > Firmware** and choose **All categories**.
2. Type **AirTag Scanner** into **Search firmware**. The matching group opens even if you had it folded up.
3. Look under **Not available from this workspace**. The row says "The project publishes source code only, so there is no firmware file to flash."

The row has no **Flash** button because Cyber Controller lists this profile as source only. The search filters the list on the page without checking the project's latest release. If you already have a binary, the separate [Your firmware files](custom-local-bin.md) panel can inspect it. A change of USB cable won't affect this part.

If you already have a working scanner, leave its firmware alone and go straight to the connection check below.

## Match the board to the project

For a plain development board, start with [ESP32 AirTag Scanner by MatthewKuKanich](https://github.com/MatthewKuKanich/ESP32-AirTag-Scanner). Read the chip marking on the module. The profile lists **ESP32 Generic** with 4 MB of flash and **ESP32-S3 Generic** with 8 MB. Check the flash capacity on the exact part you're buying. A seller may also quote the amount of PSRAM, which is separate.

For a **2.8-inch CYD touchscreen**, the profile describes a classic ESP32 with 4 MB of flash and an ILI9341 display. Thanks to [hevnsnt](https://github.com/hevnsnt/CYD_ESP32-AirTag-Scanner) for the CYD fork linked in the profile. Compare the board revision and display controller against that project's instructions. An ESP32 build can start and print readable text while leaving the panel dark.

If you need to install the firmware, follow the chosen project's build and upload instructions for your board. Save anything you want to keep on the board first, including a way to restore its current software. If the build gives you several files, keep them together. An application file on its own may lack the bootloader and partition table a blank board needs.

## Check the USB link

Use a cable you've transferred data with before. A power light can come on with a charge-only cable. Close the uploader's serial monitor so Cyber Controller can open the port.

1. In **Device > Dashboard**, click **Scan Ports**. Find the board under **Devices**, select its row and click **Connect**.
2. Expand **Serial Terminal**. Compare the port in the heading with the one you picked. With several boards attached, **Terminal** lets you open each connected port separately.
3. Look for readable output from the board. The connection line comes from Cyber Controller. A startup message or a report from the scanner tells you more. On a CYD, also check the screen.

If the text is scrambled, click **Disconnect**. In **Settings**, check **Serial Defaults > Default baud** against the build. The profile lists 115200. Click **Save Settings** and reconnect. **Flash baud** affects writing firmware, so changing it won't fix the text.

**Hunt > BLE > BLE scan reports** collects output from connected devices. Check **Source** first. A reported label can be a name or an address. Seeing a familiar name here can't identify a tag or tell you who owns it.

## When the scanner is quiet

**No port appears.** Try a direct USB connection. Check whether the computer sees the board before trying **Scan Ports** again. A board with a CP210x or CH340 bridge may need the matching driver. On Linux, check that your account can open the serial port.

**An external uploader can't connect.** Click **Disconnect** in Cyber Controller. If the board has BOOT and EN or RESET buttons, a common way to enter download mode is to hold BOOT, tap EN or RESET and release BOOT. Check the board maker's sequence first. After the upload, reset with BOOT released so the scanner can run.

**The board keeps restarting.** Look for the same startup text repeating. Check power and the cable first. If the trouble began after an upload, compare the build's chip and flash requirements with the module. Don't erase a board to fix an empty list of detections.

**The terminal works but the list stays empty.** This profile has no dedicated reader that turns scanner output into rows in **Hunt > Targets**. Compare the output with what your build documents. If you have your own working Find My tag, you can use it as a check. Silence doesn't rule out a tracker.

A report doesn't say who owns a tag or whether it's following you. Signal strength changes with walls and even the way you hold the board. Keep addresses and location history private. If you suspect stalking, preserve the evidence and seek help without confronting anyone.

[Cyber Controller board list and project links](https://github.com/LxveAce/cyber-controller/blob/dev/src/config/profiles/airtag_scanner.json)
