# Before you plug in the board

These instructions are for 2.1, still in development. Version 2.0.1 lacks the manual firmware choice and image review shown here.

Write down the board model and revision. For a radio board, check the band and fit the correct antenna before applying power. Keep a private copy of any settings you need. An optional pre-flash backup covers eligible ESP writes. Copy removable cards separately.

If you're installing the app on Windows, see [Setup and optional components](../guides/windows-setup.md). Open Cyber Controller. If the launcher asks, choose **Normal GUI (Recommended)** for a desktop window or **Web based** for a browser. Closing that window quits Cyber Controller. Read **Authorized use only** and choose **Accept** if you agree.

Use **Ctrl+K** to find a page or command. **Ctrl+M** switches between **Simple** and **Pro**. If a tool is missing from the sidebar, check **Settings > Restore full layout** and **Save Settings**. Use **Redock** to bring a detached view back.

Check **Settings > Safety & Disclaimers** in Pro before connecting unfamiliar hardware. With **Connect boards when they arrive** on, opening the port can restart a newly connected board. The app leaves boards that were already plugged in alone. **Identify boards as soon as they connect** sends commands. Leave that off if a board might be locked.

## If you want to read an existing board

Open **Device > Dashboard**. Plug in one board with a USB data cable and click **Scan Ports**. Under **Devices**, select the port that appeared and click **Connect**. Expand **Serial Terminal** to see what the board prints.

To remember a port, go to **Settings > Serial Defaults**, click **Refresh ports**, choose **Default serial port** and click **Save Settings**. Saving a port doesn't connect the board. Next time you open that port, a different board might be using it.

An open port can show **Connected. Not identified yet.** Wait for a recognizable reply before trusting a firmware name. **Identify** sends commands that can count as failed password attempts on a locked board. A single wrong answer can erase a board. Don't guess. If the question asks for a password to confirm erasure, even the correct password can erase it.

If two firmware names disagree, check the startup text and the installed version independently. A name printed during a scan can come from a nearby device. **Choose the firmware by hand** is for a connected board whose firmware you already know. Choose **Firmware** and read the warning. To accept it, tick **I understand these consequences.** Then choose **Use this firmware**. This changes how the app reads and talks to the board without flashing it. **Remove my choice** clears the override.

Check [board warnings and STOP ALL](../guides/board-warnings.md) before disconnecting. Closing a serial port doesn't stop the board.

## If you want to install firmware

You can skip **Connect**. If you already opened the port, wait for any work to finish and click **Disconnect**. Leave the board plugged in.

1. Open **Device > Firmware**. Select the correct **Target Port**. Check the target text below the list.
2. Set **All categories** and search for the name in the [guide index](../README.md). If the row says **Not available from this workspace**, read its reason. Changing the port won't supply a missing release.
3. On an available row, open **No build chosen**. The list loads when you open it. Match the board revision and display before going further. A single choice can still be wrong for your board.

Use **Find and compare builds** for a longer list. Read [how to choose the write mode and save a backup](../guides/firmware.md) and the project guide before you click **Flash**. The app names the firmware and port when it asks whether to overwrite the board. Check the build separately. Once the write starts you can't undo it halfway through.

## If you're holding a USB stick

Back up the whole stick. For PC images, open **Device > Software OS**. **Prepare image** leaves the drive alone. Check the release and verification result before accepting the erase warning. **Write image to reviewed drive** erases every volume and can't be cancelled once it starts.

For a Pi card, open **Device > Firmware > SD card images**. Check the available releases with **Image profile** and **Find images**. Use **Find removable drives** to list possible destinations. Check **Image release** and **Target drive** together. **Review and write image** asks before overwriting the whole drive. A safe stop request won't interrupt a write already in progress. Wait for readback.

[What support means](support-levels.md) | [Troubleshoot setup](setup-troubleshooting.md)
