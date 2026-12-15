# Make an Arch Linux installer USB

The Arch Linux project publishes an x86_64 installer ISO for PCs. Make the stick on a computer running Cyber Controller, then take it to the PC where you want Arch. You can stop at the installer prompt to test the stick.

There are two separate decisions about erasing disks here. **Making the stick replaces every partition on it.** Later, installing Arch can erase a disk inside the PC. Keep backups of both somewhere else, and unplug the backup drive before you begin.

## Set aside a stick

Check the ISO size on the Arch download page. Use a dedicated USB stick with room for the whole image. Free space on a particular partition doesn't matter because the writer replaces the partition layout. You don't need to format the stick or unpack the ISO.

Have an internet connection for the download and space for a copy of the ISO on the computer. You'll also need the `cyber-controller` command in a local terminal. On Linux and macOS the writer checks for administrator rights before asking you to erase anything. On Windows you may need an elevated terminal for raw disk access.

## Get the command

1. Insert the stick and open **Device > Software OS**.
2. Choose **Arch Linux** under **Operating System**. The description should mention the x86_64 installer.
3. Look for the drive name and capacity in **Target USB (removable)**. If the stick was already in when you opened the page and you're unsure which entry it is, eject it safely, click **Rescan**, then insert it and scan again. Look for the entry that came back.
4. Click **Get flash command**. In **Log**, find the line beginning with `cyber-controller --flash-os arch --target`. Check the device at the end before you copy the whole line.

Nothing has been written yet. Run the command in the computer's terminal. Keep the confirmation prompt enabled.

## Check the release before you answer

The command looks up the ISO and its SHA-256 checksum in Arch's release feed. It also looks for the signing key fingerprint there. The separate `.sig` file signs the ISO itself.

Read the messages above the erase question. If you see **using bundled version**, the lookup failed and the app has used a saved release entry. It may still need to download the ISO. Compare that version with the one on Arch's download page.

If the terminal reports a missing fingerprint or a skipped GPG check, stop and verify the ISO using Arch's instructions. A matching checksum tells you whether the file matches the published digest. You still need to establish who signed it. If either check fails, get a fresh copy from Arch and its matching signature.

At **ERASE EVERYTHING**, compare the model, capacity and volume labels against your stick. If you're sure, type the device path the prompt requests. Leave the stick connected through **verifying write (read-back)**. Wait for **Arch Linux USB is ready** before ejecting it.

## Boot the installer

Connect the stick before turning on the destination PC. Choose the USB device from the computer's one-time boot menu. When the Arch installer environment opens, the stick has done its job. Check that networking works before you start fetching packages. If wireless setup stalls, try a wired connection.

For the next step, follow the [Arch installation guide](https://wiki.archlinux.org/title/Installation_guide). Identify the internal disk again on this PC. The device path you used to make the stick belongs to the other system.

## Where did it stop?

- **Drive selection refused** means the command couldn't confirm the target. If you moved the stick, get a fresh command. Don't reuse a path from an earlier scan.
- **Read-back verification FAILED** means the writer couldn't confirm the copy. Try a direct port and a known-good stick before making another copy. Leave the suspect one out of the boot menu.
- If the PC skips the stick, check USB boot support and try another port. For a firmware security warning, check the Arch instructions for your boot mode before changing any settings.
- If you saw the installer but the installed system won't start after removing the stick, check the internal disk's boot entry and the boot mode used during installation. Rewriting the USB won't repair that entry.

[Arch Linux downloads and signatures](https://archlinux.org/download/) | [Cyber Controller OS catalog](https://github.com/LxveAce/cyber-controller/blob/dev/src/config/os_catalog.json)
