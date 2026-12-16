# Set up ESP32 Bit Pirate with the probe leads off

This guide follows the development version for 2.1. Some controls shown here are missing in 2.0.1.

ESP32 Bit Pirate is geo-tp's firmware for talking to electronic parts on a workbench. You can use an ESP32-S3 to check a sensor over I2C or read the serial output of a board you're building. Older notes call the project ESP32 Bus Pirate. It's separate from the Bus Pirate hardware by Dangerous Prototypes.

For the first start, leave the circuit you're working on disconnected. It's much easier to tell whether a problem comes from the USB connection or the wiring if you test them separately.

## Pick a board you can actually wire

Start with the connector on the part you want to test. If you plan to use a breadboard, check which pins you can reach once the module is plugged in. The [Bit Pirate profile](https://github.com/LxveAce/cyber-controller/blob/dev/src/config/profiles/bit_pirate.json) includes the Seeed XIAO ESP32-S3 and ESP32-S3 DevKit. A DevKit listing can cover several memory sizes. Ask for the exact module code and check it against the build notes.

The M5 Cardputer has its own keyboard. Before choosing one for a bench project, compare the accessible pins with the ones your circuit needs. The profile also lists the M5 AtomS3 Lite and Stamp S3. A board sold as a Stick needs a closer look. Check the actual processor because the Bit Pirate profile expects an ESP32-S3 throughout.

For LilyGo boards, there's a separate entry for the T-Display-S3 and for the T-Embed CC1101. The latter names a CC1101 radio. Installing that build on another board won't add the missing hardware. A screen that lights up doesn't establish that the rest of the pin assignments match.

You'll need a USB data cable and suitable leads for the connectors. Before you buy adapters, compare the signal voltages in the two devices' specifications. A breakout board that accepts 5 V power can still use a different voltage on its data pins.

## Start with USB

1. Copy any files or settings you need from the existing firmware. Leave the probe leads off and connect just the ESP32-S3 to your computer.
2. Open **Device > Dashboard** and click **Scan Ports**. If the port is open, select it and click **Disconnect**. Close any serial monitor or browser tool that has the same port.
3. In **Device > Firmware**, choose the board under **Target Port**. Search for **Bit Pirate**. Open **No build chosen** on the **ESP32 Bit Pirate** row.
4. Compare the whole filename with [geo-tp's release notes](https://github.com/geo-tp/ESP32-Bit-Pirate/releases). The profile describes names like `bit_pirate_16_<board>.bin`. Look at the board part of the name. The chip check alone can't distinguish a XIAO from a Cardputer.
5. Use **Profile setting**. **App only** can't split the merged file. If you need a copy, choose **Back up this board before flashing** locally with remote access off. Click **Flash**. Read the name and port in the overwrite question before accepting. The app expects a single merged image. Keep the board plugged in until **Flash output** gives a final result.

Check the board starts into Bit Pirate. On a board without a display, go back to **Device > Dashboard**, select the port and click **Connect**. Open **Serial Terminal** and check the port in its heading. If other boards are connected, **Terminal** gives each connected port a separate view.

**Capabilities** says **Profile only**. The firmware has its own serial interface. Cyber Controller doesn't supply a Bit Pirate command menu. Check the [project wiki](https://github.com/geo-tp/ESP32-Bit-Pirate/wiki) for the prompt and serial settings for your build. For garbled text, compare the documented speed with **Settings > Serial Defaults > Default baud**. Save a change with **Save Settings** and reconnect. **Flash baud** controls the writer separately.

## Try a known circuit

Work on equipment you own or have permission to inspect. For a first check, use a familiar low-voltage sensor with a published pinout. Power down before moving leads. Match the pin assignments for the specific board and firmware mode to the sensor documentation. The same GPIO number may have another use on a board with a display.

ESP32 GPIO uses 3.3 V logic. Keep 5 V signals away from the pins and use a suitable level shifter if the other side needs one. Check where the circuit gets its power so you don't feed it from two supplies. For ordinary non-isolated connections, use a common ground.

- For I2C, check SDA and SCL and where their pull-ups connect. A pull-up can put the wrong voltage on a line even when neither side is sending.
- For a logic-level UART, check that transmit goes to receive in each direction. The serial speed of the part on the bench can differ from the speed of the USB console.
- For SPI, compare the clock and chip-select labels with the sensor pinout. Trace the data lines by direction if the two diagrams use different names.

After you restore power, use the sensor's documented read-only check. An expected reading from a known part tells you more about the wiring than a working USB prompt.

## When the first check fails

**No port appears.** Try a cable you know carries data. If there's a USB bridge, check its marking before installing a CP210x or CH34x driver. A native USB connection may come back on a different port after reset. On Linux, check serial permissions.

**The board won't connect for flashing.** Use **Download mode help**. On a board with BOOT and RESET, hold BOOT, tap RESET once and release BOOT when it connects. If you raised the flash speed earlier, try **115200** under **Settings > Flash Defaults**.

**Wrong display, repeated resets or a size error.** Check the exact build and installed flash capacity. If verification fails or the app says a write may have happened, inspect the board before retrying. Leave the leads off until it starts reliably.

**The circuit stays silent.** Power down and check the mode, common ground and signal levels before moving a wire. If a pin has seen excessive voltage or a part gets hot, stop and check for damage. Changing firmware won't repair a damaged pin.

Radio functions need the appropriate hardware and permission to transmit. Keep to local limits and respect the **CONTROLLED-LAB-ONLY WARNING** on offensive commands.

[ESP32 Bit Pirate](https://github.com/geo-tp/ESP32-Bit-Pirate) uses the MIT license.
