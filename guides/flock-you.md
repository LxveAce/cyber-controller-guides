# Flock-You and the camera match label

This guide follows the development version for 2.1. Some controls shown here are missing in 2.0.1.

Colonel Panic's Flock-You listens for radio traffic that resembles signals from a Flock Safety automated license plate reader. If you have a board running the Wi-Fi edition, Cyber Controller can read its reports. You can check the serial link without waiting for a detection.

Keep reception passive and check local rules. Work only where you're authorized to monitor. Never interfere with a camera or touch someone else's equipment.

## Check the firmware before changing anything

Open **Device > Firmware**. Choose **All categories** and enter **Flock-You** with the hyphen. Search opens the matching group. In **Not available from this workspace**, the row says the project publishes source code only. That's Cyber Controller's classification. This page doesn't offer a build or a **Flash** button for Flock-You.

The [board entry](https://github.com/LxveAce/cyber-controller/blob/dev/src/config/profiles/flock_you.json) describes an **ESP32-S3 Generic** with 8 MB of flash. Check both details before buying. An ESP32 with 8 MB can still have the wrong processor. A board from the same maker may also run different software, such as OUI-Spy. Ask which firmware and revision come installed.

For a fresh installation, consult the PlatformIO instructions in [Colonel Panic's Flock-You project](https://github.com/colonelpanichacks/flock-you). Compare any display or alert hardware with the board the build expects. The generic entry doesn't establish the pin assignments. Keep a copy of any records and settings you need before replacing firmware.

## Read an installed board

1. Close any serial monitor in your development environment. Connect the board with a USB data cable.
2. Open **Device > Dashboard** and click **Scan Ports**. Select the board's port under **Devices** and click **Connect**.
3. Expand **Serial Terminal**. Check the port beside the heading. With several boards connected, you can open **Terminal** and choose one port to read on its own.
4. Look for a line beginning with `[flockyou]`. Readable startup or status text from the board gives you a check on the connection even when there are no reports.

The Flock-You firmware that Cyber Controller recognizes has no serial command menu. An empty command list in **Operate > Console** is expected.

## Two lines can describe one observation

You may see a readable status line followed by a line of JSON in braces. Cyber Controller reads the JSON to make a camera entry. The readable line alone never adds one.

In **Hunt > Targets**, check **Source** against the port you were reading. The list is shared with other connected devices. Look for **Flock Safety (OUI/IE match)** under **Vendor**. The letters refer to clues in an address prefix and in information a device sends in a Wi-Fi frame. If there's no network name, **SSID / Name** may show the detection method instead.

A match can't confirm the hardware, its location or who operates it. The separate **Map > Flock / ALPR** page can display camera locations for an area. Its markers don't verify what the board heard. Keep identifiers and locations out of public posts.

## Review your own GPS log

Under **Map > Flock / ALPR**, open **Local GPS log and heatmap**. Enter the **Full local path** to a Flock GeoJSON file and click **Open log**. The limits are 16 MiB and 5,000 features. Compare timestamps with your own trip. A brighter square means more rows there. A long stop can produce many rows at one position. Opening the log leaves the community map unchanged.

## If the display and the report disagree

**There's no port.** A power light can come on with a charge-only cable. Try a known data cable directly at the computer. For a USB bridge, match the driver to the chip, such as CP210x or CH340. On Linux, check your account's serial permissions.

**PlatformIO can't open the port.** Click **Disconnect** on the dashboard and close your development environment's serial monitor. If the uploader opens the port but gets no answer, follow the board's download-mode instructions. On many S3 boards you hold BOOT, tap RESET and then release BOOT. Check the port again after the reset.

**The text is garbled.** Click **Disconnect** first. Compare **Settings > Serial Defaults > Default baud** with the firmware. The profile lists 115200. Click **Save Settings** and reconnect. If you get readable text but a blank screen, check whether the installed build supports that display before replacing anything.

**Status appears but the list is empty.** Check for a complete JSON report with a device address. An incomplete line or a missing address won't make a camera row. Compare your build's output with the [Flock-You reader](https://github.com/LxveAce/cyber-controller/blob/dev/src/protocols/flock_you.py) and the [code that fills the list](https://github.com/LxveAce/cyber-controller/blob/dev/src/core/target_ingest.py). A quiet detector can't rule out a camera.

When you're finished, select the board on **Dashboard** and click **Disconnect** to free the port for another program.
