# Which HaleHound board do you have?

This guide follows the development version for 2.1. Some controls shown here are missing in 2.0.1.

JesseCHale's HaleHound-CYD runs on ESP32 touchscreen boards. It brings Wi-Fi and Bluetooth tools to the display and can use extra hardware for other radio bands and NFC. If you've found HaleHound in Cyber Controller and can't find the **Flash** button beside it, you haven't missed a setting.

## Check what Cyber Controller can install

Open **Device > Firmware**. Leave **All categories** selected and type **HaleHound** in **Search firmware**. Find the row under **Not available from this workspace**. Cyber Controller treats this profile as source only, so the row gives a reason in place of a build picker.

You can do this check before you buy a board or connect a cable. Changing drivers or putting a board in download mode won't make a build appear. If you already have a working HaleHound unit, skip the installation work and check it on its own screen.

## Read the marking on the back

The [HaleHound profile](https://github.com/LxveAce/cyber-controller/blob/dev/src/config/profiles/halehound.json) lists four boards. They all use a classic ESP32 with 4 MB of flash. The display controller and any extra board fitted to the headers matter just as much as the processor.

- **ESP32-2432S028R** is the 2.8-inch CYD entry called `esp32-cyd`. The profile names an ILI9341 display.
- **QDtech E32R28T** is also a 2.8-inch ILI9341 board. Keep the QDtech code when comparing board instructions. Screen size and controller alone won't distinguish it from the first one.
- **QDtech E32R35T** is the 3.5-inch version. This entry names an ST7796 display.
- **NM-RF-Hat** has its own entry. Check the carrier and main board together against the project documentation.

If a listing only says CYD, ask for a clear photo of the board code. Check exactly which modules are fitted. The profile mentions the CC1101, NRF24L01 and PN532. That doesn't mean a bare touchscreen board comes with any of them. If you need a card or GPS accessory, check the connector and firmware support for that revision before buying.

**Read board** on the Dashboard tells you the chip and capacity. It can't identify a screen. **Detect CYD panel** overwrites what you have with a probe and can suggest a Marauder build. You'll need to reinstall working firmware even if it finds no panel.

## Starting with a blank board

Use [JesseCHale's installation notes](https://github.com/JesseCHale/HaleHound-CYD) for the exact model. Check the release's instructions for a first install before picking a file. A file marked OTA updates an existing system. Don't write it as a complete image on a blank board. If you can't establish which file or build the project intends for your display, stop there.

Save any settings you need from the previous installation and copy any microSD files privately. Use a known data cable. Keep power stable during the install and leave Cyber Controller disconnected while another installer owns the port. Wait for that installer to finish before opening a serial monitor.

Check the screen after startup. Look for a steady picture and a touch response that lines up with the control you tapped. Test an ordinary menu before adding hardware. If you get an inverted image or the taps land in the wrong places, check your display revision first. Use the calibration procedure for the installed version if it offers one.

## Check USB separately

On **Device > Dashboard**, click **Scan Ports**. Select the board, click **Connect** and expand **Serial Terminal**. Make sure the port shown at the top belongs to the CYD. For more than one connected board, use **Terminal** to look at the ports separately.

**Capabilities** says "Serial monitor only. Event formats are unverified." HaleHound uses its touchscreen for control. The serial connection may show only diagnostic text or pass through data from another device. Don't expect a matching button in Cyber Controller for every menu item or a copy of the screen in **Hunt > Targets**. Use **Disconnect** when you're finished with the port.

## If only part of the board works

**The display works but no port appears.** A charging cable can power the screen. Try a data cable at another USB socket. Check the chip beside the USB connector and use the matching driver if needed. A CH340 bridge uses the CH34x driver family. On Linux, check serial permissions if the device appears but won't open.

**The screen stays blank or the board restarts.** Check that the build matches the printed code. If an external installer reports a connection failure, close other serial programs and check its download-mode instructions for your board. If the write failed partway through, save its last error before trying again.

**It resets when an accessory is fitted.** Disconnect power before changing modules. Check the supply rating against the combined load, especially for modules with a power amplifier. Don't assume the display board's 3.3 V output can supply the extra current. Compare connector orientation and antenna requirements with the hardware documentation. For a missing PN532, check the interface setting against the build's requirements.

**Deauth** can disconnect Wi-Fi clients. A captive portal can collect sensitive input. Follow the **CONTROLLED-LAB-ONLY WARNING** and obtain explicit permission before testing. Jamming can disrupt other radio users. Take the **ILLEGAL TRANSMISSION WARNING** seriously and never transmit interference. An action started on the touchscreen may never pass through a Cyber Controller prompt.

[HaleHound-CYD by JesseCHale](https://github.com/JesseCHale/HaleHound-CYD) includes the project's board and installation notes.
