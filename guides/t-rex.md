# T-REX on a LilyGo T-Deck

This guide follows the development version for 2.1. Some controls shown here are missing in 2.0.1.

T-REX is Abdallah Natsheh's firmware for a pocket terminal with a keyboard and screen. It includes Wi-Fi and Bluetooth tools for authorized testing. You use Cyber Controller to install the release. Once it starts, use the keyboard on the T-Deck to work with the firmware.

**BadUSB can type commands into the connected computer.** Use an authorized test computer. Don't plug an unfamiliar handheld into a machine where you have sensitive work open. Check what firmware is already on the device before connecting USB, especially if you bought it secondhand.

## T-Deck or T-Deck Plus?

Read the model on the device or its packaging. If you're buying a board, ask which model will ship and whether you get a battery and enclosure. If you need GPS, check the hardware list for the exact revision. A picture of a cased unit doesn't tell you what's inside.

The [T-REX profile](https://github.com/LxveAce/cyber-controller/blob/dev/src/config/profiles/trex.json) lists both the **LilyGo T-Deck** and **LilyGo T-Deck Plus** with an ESP32-S3 and 16 MB of flash. Each has a keyboard and display. That gives the app no way to distinguish them by reading the chip alone.

Have a USB data cable ready. If your particular unit includes a radio with an external antenna connector, fit the matching antenna before applying power. Save the settings you need from the current firmware and make a separate copy of any microSD files. Keep personal data and captures private. Check how you'll get back to the current firmware before you replace it.

## Find the port and the release

1. Close any browser tool or serial monitor connected to the T-Deck. Connect the data cable and open **Device > Dashboard**. Click **Scan Ports** and check which port appeared. If Cyber Controller already has that port open, select it and click **Disconnect**.
2. Go to **Device > Firmware**. Select the T-Deck under **Target Port**. Search for **T-REX**, including the hyphen.
3. Open **No build chosen**. Compare the entire filename with the [release notes](https://github.com/abdallahnatsheh/T-REX-FIRMWARE/releases). Check whether the file covers your model. The first file listed might be for the other board.
4. Leave **Profile setting** for this merged image. **App only** can't split it. For a local [backup](firmware.md) with remote access off, tick **Back up this board before flashing**. Click **Flash** when you're satisfied with the match. Read the firmware and port in the overwrite prompt. If either is wrong, cancel and check the selection. Once you've confirmed, wait for the last message in **Flash output**.

Cyber Controller expects a merged `.bin` for the board. If the release only describes an update file for an existing installation, check with the project before using it. A filename ending in `.bin` alone won't tell you whether it includes everything a blank board needs.

## Start at the handheld

**Capabilities** lists **Profile only**. You can read serial output, but the profile doesn't give you a remote T-Deck menu.

Check the screen for the T-REX command line after the board restarts. Try typing and clearing a few characters on the keyboard without submitting a command. A readable prompt and working keys give you a first check independent of the USB connection.

If you'd like to see what the board sends over USB, return to **Device > Dashboard** and use **Scan Ports** again. Select the current port and click **Connect**. Expand **Serial Terminal** to read any output, or open **Terminal** and choose the port. T-REX has no dedicated Cyber Controller command set. You might see a prompt on the handheld and no text at all on the computer.

**Deauth** can disconnect Wi-Fi clients. The profile's **evil-AP** function can impersonate a network. Follow the **CONTROLLED-LAB-ONLY WARNING** and limit tests to equipment and networks you have explicit permission to test. On-device actions don't pass through Cyber Controller's confirmation dialog. Check the handheld itself when you finish. Closing the serial connection doesn't prove a radio has stopped.

## Which part failed?

**No port appears.** Try another data cable directly on the computer. If the device shows up in the operating system with a driver warning, identify its USB interface before installing a driver. Check serial permissions on Linux. After a restart, the port can disappear briefly or return under a different name.

**The app can't connect.** Check that no other program has the port open. Read **Download mode help** and check LilyGo's instructions for your model before using a button sequence. If you've set a high **Flash baud**, try **115200** under **Settings > Flash Defaults** and click **Save Settings**.

**The display is blank or the board keeps restarting.** Compare the file with your exact model and check that the board has the expected flash capacity. If the app says **Nothing was written**, read the reason above it. If a write may have happened, check the board before retrying and keep the last error.

**Only GPS or storage is missing.** Check whether that hardware is present and supported by the chosen release. For a fitted GPS receiver, allow time with a clear view of the sky. For card errors, power down and reseat the card. Check your backup before changing its format. For lock or recovery questions, consult the instructions for the installed version before risking the stored data.

[T-REX by Abdallah Natsheh](https://github.com/abdallahnatsheh/T-REX-FIRMWARE) uses AGPL-3.0.
