# Before you plug in the board

Write down the board model and revision. For a radio board, check the band and fit the correct antenna before applying power. Keep a private copy of any settings you need. Don't count on an automatic backup.

Open Cyber Controller. If the launcher asks, choose **Normal GUI** for a desktop window or **Web based** for a browser. Both show the same workspace.

## If you want to read an existing board

Open **Device > Dashboard**. Plug in one board with a USB data cable and click **Scan Ports**. Under **Devices**, select the port that appeared and click **Connect**. Expand **Serial Terminal** to see what the board prints.

If the app says **Connected. Not identified yet.**, the port is open. Wait for a recognizable reply before trusting a firmware name. **Identify** sends commands that can count as failed password attempts on a locked board. Leave an unlock or erase prompt alone until you know what the board is asking.

## If you want to install firmware

You can skip **Connect**. If you already opened the port, wait for any work to finish and click **Disconnect**. Leave the board plugged in.

1. Open **Device > Firmware**. Select the correct **Target Port**. Check the target text below the list.
2. Set **All categories** and search for the name in the [guide index](../README.md). If the row says **Not available from this workspace**, read its reason. Changing the port won't supply a missing release.
3. On an available row, open **No build chosen**. The list loads when you open it. Match the board revision and display before going further. A single choice can still be wrong for your board.

Read the project guide before you click **Flash**. The overwrite question names the firmware and port. Check the build separately. Once the write starts you can't undo it halfway through.

## If you're holding a USB stick

Open **Device > Software OS** for PC images. **Get flash command** prints a command in **Log**. Running it can erase the whole drive. Back up the stick and recheck the device name before confirming anything.

[What support means](support-levels.md) | [Troubleshoot setup](setup-troubleshooting.md)
