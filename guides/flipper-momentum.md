# Install Momentum on a Flipper Zero

This guide follows the development version for 2.1. Some controls shown here are missing in 2.0.1.

Momentum is Next-Flip's custom firmware for the Flipper Zero. Cyber Controller can install the part that runs on the Flipper itself. If you want the apps and databases supplied with the release too, read the note about the microSD card below before you start. It can save you a second install.

## Start with the Flipper on its own

Check that you're updating the Flipper Zero itself. Its STM32WB55 runs Momentum. A Wi-Fi development board plugged into the header has its own processor and firmware. Set that board aside for now.

You'll need a USB-C data cable and a working microSD card for the files that live outside internal storage. If you're buying a used Flipper, check that its USB connector carries data and that the device can read a card. A charging symbol only tells you it has power.

Connect just this Flipper. Quit any desktop updater and close any browser tab that has the device open. Cyber Controller uses Flipper Devices' qFlipper tool, which looks for the Flipper on USB itself. Leaving another one connected makes it harder to tell which device the tool will find.

## Prepare the installer and your files

1. Open **Device > Dashboard** and expand **Flipper Zero**. Look for **qFlipper-cli found** and the source beside it. Cyber Controller needs `qFlipper-cli` to install Momentum.
2. On Windows, click **Get qFlipper-cli** if the card offers it. Wait for **qFlipper ready**. On Linux or macOS, install [qFlipper by Flipper Devices](https://github.com/flipperdevices/qFlipper) and make sure `qFlipper-cli` is on PATH.
3. Choose **Backup internal storage** if available. In **Back up to folder**, enter a private folder or use **Browse** where offered. Select **Use folder**. Watch the Flipper for prompts and check the folder after **backup complete**.
4. Copy the microSD contents separately. Keep the backup and the card copy private, especially if you have saved remotes or access cards.

If you see **qFlipper GUI only**, check the Momentum row under **Not available from this workspace**. A message about a missing `qFlipper-cli` explains why there's no **Flash** button. The graphical app can still install a package. After installing the CLI, reopen the workspace when idle if the Firmware list still reports it missing.

## Install the matching release

For a full install with SD resources, use **Install from file** in the graphical qFlipper app with the complete [Momentum package](https://github.com/Next-Flip/Momentum-Firmware/releases). The command-line route below extracts `firmware.dfu`. It leaves out the SD resources even when they're in the archive.

For the core firmware in Cyber Controller, follow these steps.

1. If the Dashboard has an open serial connection, select the port and click **Disconnect**. Open **Device > Firmware**.
2. Select the Flipper under **Target Port**. The page requires a port so Cyber Controller can free it before qFlipper takes over.
3. Search for **Momentum** and open **No build chosen**. Use **Find and compare builds** and **Choose** to match the package to Next-Flip's release notes. The profile looks for `.tgz` and `.tar.gz` packages and skips SDK and script archives.
4. Click **Flash** and read the firmware name and port in the overwrite question. If they match, confirm and leave USB connected until **Flash output** gives a result.

## After the restart

Check the version on the Flipper. **Tool finished. Board contents unverified** means the tool finished without reporting an error. Cyber Controller can't verify the installed firmware through qFlipper. If Momentum boots but apps or databases are missing, check that the card is readable and that you installed the resources for this release.

For a second check, close the installer and return to **Device > Dashboard**. Click **Scan Ports**, select the Flipper and click **Connect**. If you see **Connected. Not identified yet.**, read the warning before you choose **Identify**. It sends a command. Never use it at an unlock prompt.

Once the app recognizes the Flipper, select it in **Operate > Console**. Try **Device / firmware info** and read the reply in **Activity**. **List installed apps** is useful if the device starts but a familiar app is missing. A sent command alone tells you nothing about the reply.

## When the update stalls

**No port appears.** Try a cable you've used for file transfers and connect directly to the computer. Check the USB device list in your operating system. If a driver or permission problem shows there, fix it before scanning again.

**Nothing was written.** Read the preceding error. If it names a package, check the release and network connection. If it names qFlipper, revisit the Dashboard card. Changing the serial baud won't install the tool.

**Write may have happened. Check the board before retrying.** Wait until the installer is idle. Check the Flipper's screen and version. If the device stays in recovery, follow Flipper Devices' repair instructions. **Update/Repair (official firmware)** can replace Momentum.

Stay within local radio limits even if the firmware offers more frequencies. Use only your own devices and signals you have permission to test. Respect the **CONTROLLED-LAB-ONLY WARNING** on restricted commands.

Momentum and qFlipper use GPL-3.0.

[Momentum by Next-Flip](https://github.com/Next-Flip/Momentum-Firmware) | [flipper_momentum.json](https://github.com/LxveAce/cyber-controller/blob/dev/src/config/profiles/flipper_momentum.json)
