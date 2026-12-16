# Bruce on a handheld or an ESP32 board

This guide follows the development version for 2.1. Some controls shown here are missing in 2.0.1.

BruceDevices, Pr3y and contributors maintain Bruce. It puts tools for working with hardware and radio devices on a handheld. A Cardputer gives you a keyboard and screen. On the bench you can also use Cyber Controller to read the board's replies over USB. If Bruce is already running, skip the install and try the shell check below.

## Read the model number, then check the parts

Start with what you want to use on the bench. For example, if you need a display and buttons, a board with both fitted saves you the work of matching a separate screen and its pin assignments to a build.

The Bruce profile makes these distinctions.

- The **M5StickC Plus2** entry uses a classic ESP32. The **M5Cardputer** entry uses an ESP32-S3. Match the whole product name on the case, especially any suffix. An S3 label alone won't distinguish different keyboards.
- The **CYD-2432S028** entry uses an ILI9341 display. Check the number on the back and the screen controller before buying. Photos of similar yellow boards often look identical.
- The profile lists the LilyGo T-Deck, T-Dongle-S3 and T-Embed CC1101 separately. It specifically names a CC1101 on the T-Embed variant. Ask for the exact edition if the listing just says T-Embed.
- For generic ESP32, C5 and C6 boards, check the current Bruce release for a build for that board first. The generic entry can't confirm how a particular manufacturer wired its screen.

### Does the menu mean the part is fitted?

No. A CC1101 handles sub-GHz radio. A PN532 is a separate NFC controller. An infrared receiver can't replace an IR emitter, and an nRF24 module isn't interchangeable with a CC1101. Check the parts list against the board in your hand. A card slot and a microSD card are separate purchases on some kits.

For an external module, compare its supply and logic levels with the manufacturer's pinout. Power off before changing wiring. Check the selected bus and any shared pins, especially if an SD card or screen already uses SPI. Fit the correct antenna before supplying power to radio hardware. Get the basic board working before adding optional parts.

## Install the standalone build

Save the current configuration and any files you care about. Keep a private copy of the card. A flash backup doesn't cover the removable card. Use a trusted firmware release and a computer you control. BadUSB functions can make a connected board act like a keyboard.

1. Open **Device > Dashboard**. Connect a USB data cable and click **Scan Ports**. Note the new port in **Devices**. If the port is open in an idle session, click **Disconnect**. Close any other serial monitor.
2. In **Device > Firmware**, click the board's row under **Target Port**. Search for **Bruce** and open **No build chosen**. Give the list a moment to fetch the release.
3. Check both parts of the choice. Match the board name, then look for **[LAUNCHER loader]**. For standalone Bruce, choose the matching build without that suffix. A launcher and a standalone image can name the same board.
4. Check that the standalone file is **Selected** under **Find and compare builds**. Leave **Profile setting** for this merged image. **App only** can't split it. For a local [backup](firmware.md) with remote access off, tick **Back up this board before flashing**. Click **Flash**. Confirm only if the firmware and port in the question are right. A write can replace the previous installation. Keep the board connected until you have a final result under **Flash output**.
5. If the page asks you to choose a build again, it has narrowed the choices to the chip that answered. Check the model and loader suffix again. Don't take the closest match if the right build is missing.

## Read a reply from Bruce

Once the board starts, look for a readable Bruce menu on models with a screen. Check that the buttons or keyboard work before you connect accessories. A loader menu instead of Bruce is a reason to review the filename you chose.

Return to **Device > Dashboard**. If the USB port changed, click **Scan Ports**. Select the board, click **Connect** and expand **Serial Terminal**. If an erase question appears, leave it unanswered.

Open **Operate > Console** and select the same port in **Device**. When **Commands** shows Bruce, choose **Show the shell command help** (`help`). A reply beginning with the Bruce version in **Activity** tells you considerably more than a lit screen. The serial command list doesn't mirror every on-device menu.

**CONTROLLED-LAB-ONLY WARNING** applies to offensive functions. **Replay a saved SubGHz capture** transmits a signal again. Deauth can disconnect clients and beacon spam can disrupt other users. Use only an authorized lab, observe regional limits and keep real keys and captures private.

## If you're stuck

**The computer only charges the board.** Try a known data cable directly on the computer. Check the USB bridge marking. CP210x and CH340 use different drivers, from Silicon Labs and WCH respectively. On Linux check the port's group permissions, often `dialout`. If the port is visible but busy, find the program that opened it before changing drivers.

**Failed to connect.** After **Nothing was written**, check **Download mode help**. Where the board uses BOOT and EN, hold BOOT, tap EN and release BOOT when the tool connects. Handheld buttons vary, so use the maker's boot instructions for that revision.

**A blank display or repeated restart.** Check serial output first. Compare the selected build, panel type and actual flash capacity. If startup fails only with a module fitted, power down and recheck the pin assignments and supply. Don't erase a working installation to diagnose a missing peripheral.

**A write didn't verify.** Keep the last lines. If the state is uncertain, check the device before another attempt. A shorter cable and a lower **Settings > Flash Defaults > Flash baud** can help an unreliable transfer. For garbled text after boot, check **Serial Defaults** instead. The profile lists 115200 for serial use.

Bruce uses AGPL-3.0.

[Bruce firmware](https://github.com/BruceDevices/firmware) | [bruce.json](https://github.com/LxveAce/cyber-controller/blob/dev/src/config/profiles/bruce.json)
