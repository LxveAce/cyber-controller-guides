# Choose Unleashed on a Flipper Zero

This guide follows the development version for 2.1. Some controls shown here are missing in 2.0.1.

DarkFlippers maintains Unleashed, a custom firmware for the Flipper Zero. The tempting button on the Dashboard is **Update/Repair (official firmware)**. It installs the official release and can replace Unleashed. To keep your Flipper on Unleashed, use the Dashboard to prepare it, then choose the release under **Firmware**.

## What to have ready

Use a Flipper Zero with a USB-C data cable. Check that you have a readable microSD card and somewhere private to copy it. You don't need an external radio or a Wi-Fi development board to do the update. Firmware meant for those accessories won't update the Flipper itself.

Before plugging in, disconnect any other Flipper. The installer finds its own device over USB, so a port selection in Cyber Controller won't protect a second Flipper left on the same computer. Close any browser updater and serial monitor that might claim the connection.

Expand **Device > Dashboard > Flipper Zero**. If Cyber Controller can't find qFlipper, use **Get qFlipper-cli** on Windows when offered. For another system, install [qFlipper by Flipper Devices](https://github.com/flipperdevices/qFlipper) and put `qFlipper-cli` on PATH. Look for **qFlipper-cli found**. **qFlipper GUI only** means the graphical app is present but Cyber Controller couldn't find the command-line program.

Use **Backup internal storage** when available. In **Back up to folder**, type the folder on this computer or use **Browse** when offered. Click **Use folder** and check for a prompt on the device. Wait for **backup complete** and make sure the backup is there. Copy the microSD separately. Saved keys or remotes on either copy deserve the same care as the originals.

## Read the archive name before you write

1. In **Device > Dashboard**, use **Scan Ports** if the Flipper isn't listed. If you're already connected over serial, select its row and click **Disconnect**.
2. Open **Device > Firmware** and choose the Flipper in **Target Port**. Cyber Controller frees that port for the update. It doesn't send a firmware image down the serial terminal.
3. Type **Unleashed** in **Search firmware**. If it's under **Not available from this workspace**, check the reason beside the name. If you just installed the tool, reopen the workspace once all jobs are idle.
4. Open **Find and compare builds** and compare the names with the [DarkFlippers release](https://github.com/DarkFlippers/unleashed-firmware/releases). The profile looks for `.tgz` or `.tar.gz` packages. It excludes scripts and SDK archives. Use **Choose** for the matching archive. If lookup fails, check the error before **Retry lookup**.
5. Click **Flash**. Read the overwrite prompt and confirm only if both the port and firmware are right. Leave the USB connection alone while **Flash output** changes.

## What came across?

When you see **Tool finished. Board contents unverified**, check that the Flipper starts and reports the Unleashed version you intended. qFlipper's exit status can't prove what's running. Cyber Controller uses the core firmware from the archive. If the screen comes back but the SD apps or databases are missing, look in the log for a note about SD resources.

Use **Install from file** in the graphical qFlipper app with the matching intact package to include those resources. Close Cyber Controller's serial connection first. **Restore internal storage** opens **Restore from folder**. Check the backup and device before accepting the overwrite prompt. It won't install a missing set of SD apps.

Once the installer has finished, reconnect from **Device > Dashboard**. If you need to identify the board, check the screen for an unlock prompt first. **Identify** sends a command. With the Flipper recognized, open **Operate > Console**, choose its port and try **Battery / charge / voltage info**. Look for the reply in **Activity**. You can also follow the port under **Terminal**. Don't expect a Flipper reply to add a row under **Hunt > Targets**.

## If the Flipper disappears

- If the Flipper charges but never shows up, try another data cable or a direct USB port. Check USB permissions on Linux. If the operating system can't see it, a refresh in Cyber Controller won't help.
- If **Flash output** says **Nothing was written**, use the last error to distinguish a missing download from a missing installer. Check the archive name before retrying.
- If the app says **Write may have happened**, check the device before repeating the update. Wait for any running tool to finish. For a Flipper stuck in recovery, use Flipper Devices' repair guidance. **Wipe MCU flash** removes the firmware. It won't fix a missing SD file.

An extra frequency in a menu doesn't grant permission to transmit there. Out-of-band operation can damage the radio. Keep replay and card emulation to equipment you own or have explicit permission to test. Follow the **CONTROLLED-LAB-ONLY WARNING** and local radio rules.

Unleashed and qFlipper use GPL-3.0.

[Unleashed by DarkFlippers](https://github.com/DarkFlippers/unleashed-firmware) | [flipper_unleashed.json](https://github.com/LxveAce/cyber-controller/blob/dev/src/config/profiles/flipper_unleashed.json)
