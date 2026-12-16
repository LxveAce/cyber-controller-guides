# Before you plug in the board

These instructions follow the unreleased 2.1 development version. In 2.0.1 you won't find the manual firmware choice or the image review shown here.

Write down the board model and revision. For a radio board, check the band and fit the correct antenna before applying power. Keep a private copy of any settings you need. An optional pre-flash backup covers eligible ESP writes. Copy removable cards separately.

On Windows, check [Setup and optional components](../guides/windows-setup.md) if you're installing the app. Open Cyber Controller. If the launcher asks, choose **Normal GUI (Recommended)** for a desktop window or **Web based** for a browser. Closing the chooser quits. Read **Authorized use only** and choose **Accept** if you agree.

Use **Ctrl+K** to find a page or command. **Ctrl+M** switches between **Simple** and **Pro**. If a tool is missing from the side bar, check **Settings > Restore full layout** and **Save Settings**. Use **Redock** to bring a detached view back.

Check **Settings > Safety & Disclaimers** in Pro before connecting unfamiliar hardware. **Connect boards when they arrive** can restart a board when it opens the port. It leaves boards already present alone. **Identify boards as soon as they connect** sends commands. Leave that off if a board might be locked.

## If you want to read an existing board

Open **Device > Dashboard**. Plug in one board with a USB data cable and click **Scan Ports**. Under **Devices**, select the port that appeared and click **Connect**. Expand **Serial Terminal** to see what the board prints.

To remember a port, go to **Settings > Serial Defaults**, click **Refresh ports**, choose **Default serial port** and click **Save Settings**. A preference doesn't connect the device or guarantee the same board will be there next time.

If the app says **Connected. Not identified yet.**, the port is open. Wait for a recognizable reply before trusting a firmware name. **Identify** sends commands that can count as failed password attempts on a locked board. A single wrong answer can erase a board. Don't guess. If the question asks for a password to confirm erasure, even the correct password can erase it.

If two firmware names disagree, check the startup text and the installed version independently. A name printed during a scan can come from a nearby device. **Choose the firmware by hand** is for a connected board whose firmware you already know. Choose **Firmware**, read the warning, tick **I understand these consequences.** and choose **Use this firmware**. This changes how the app reads and talks to the board without flashing it. **Remove my choice** clears the override.

Check [board warnings and STOP ALL](../guides/board-warnings.md) before disconnecting. Closing a serial port doesn't stop the board.

## If you want to install firmware

You can skip **Connect**. If you already opened the port, wait for any work to finish and click **Disconnect**. Leave the board plugged in.

1. Open **Device > Firmware**. Select the correct **Target Port**. Check the target text below the list.
2. Set **All categories** and search for the name in the [guide index](../README.md). If the row says **Not available from this workspace**, read its reason. Changing the port won't supply a missing release.
3. On an available row, open **No build chosen**. The list loads when you open it. Match the board revision and display before going further. A single choice can still be wrong for your board.

Use **Find and compare builds** for a longer list. Read [how to choose the write mode and save a backup](../guides/firmware.md) and the project guide before you click **Flash**. The overwrite question names the firmware and port. Check the build separately. Once the write starts you can't undo it halfway through.

## If you're holding a USB stick

Open **Device > Software OS** for PC images. Back up the whole stick. **Prepare image** leaves the drive alone. Check the release and verification result before accepting the erase warning. **Write image to reviewed drive** erases every volume and can't be cancelled once it starts.

For Pi cards, **Device > Firmware > SD card images** is separate. **Image profile** and **Find images** check release choices. **Find removable drives** lists potential targets. Read both **Image release** and **Target drive** together. **Review and write image** asks before overwriting the whole drive. A safe stop request won't interrupt a write already in progress. Wait for readback.

[What support means](support-levels.md) | [Troubleshoot setup](setup-troubleshooting.md)
