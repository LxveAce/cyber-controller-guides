# Make an Arch Linux installer USB

The image preview and write controls are in development for 2.1. You won't find them in 2.0.1.

The Arch Linux project publishes an x86_64 installer ISO for PCs. Make the stick on a computer running Cyber Controller, then take it to the PC where you want Arch. You can stop at the installer prompt to test the stick.

There are two separate decisions about erasing disks here. **Making the stick replaces every partition on it.** Later, installing Arch can erase a disk inside the PC. Keep backups of both somewhere else, and unplug the backup drive before you begin.

## Set aside a stick

Check the ISO size on the Arch download page. Use a dedicated USB stick with room for the whole image. Free space on a particular partition doesn't matter because the writer replaces the partition layout. You don't need to format the stick or unpack the ISO.

Allow space on this computer for another copy of the ISO. On Linux and macOS the app checks for administrator rights. Use the computer holding the stick.

## Prepare the installer

1. Open **Device > Software OS**. Choose **Arch Linux** under **Operating system**.
2. Under **Image source**, use **Download latest available release** for the release feed. A failed lookup can fall back to the pinned entry. **Download pinned release** still needs a connection. For **Local image (offline)**, supply the full path to the matching pinned `.iso`.
3. Insert the stick. Click **Rescan** and check the model, size and volumes under **Target drive**. An external SSD can appear here too. The writer excludes drives of 256 GiB or larger.
4. Click **Prepare image**. Wait for the preview. The drive is still untouched.

**Get flash command for source installs** shows an optional command. It doesn't include your drive selection. The command asks for the drive and confirmation separately.

## Check the release before you answer

Compare **Release**, **Image** and **SHA-256** with the intended Arch download. Read **Verification**. Arch signs the ISO itself with a separate `.sig` file. The live feed can supply a key fingerprint. The pinned Arch entry has no fingerprint, and offline preparation checks only the pinned digest.

If you see **SHA-256 matched** without a verified signature, follow Arch's verification instructions before going further. **Unverified** means neither check was confirmed. Use **Discard preview** if you can't establish the source. A failed check is a reason to get a fresh image and matching signature.

The preview expires after 15 minutes. Compare **Target** with the stick again. Only then tick the erase acknowledgement and click **Write image to reviewed drive**. You can't cancel once writing starts. Wait for **image written and read back** before ejecting. If progress disappears, use **Check status**.

## Boot the installer

Connect the stick before turning on the destination PC. Choose the USB device from the computer's one-time boot menu. When the Arch installer environment opens, the stick has done its job. Check that networking works before you start fetching packages. If wireless setup stalls, try a wired connection.

For the next step, follow the [Arch installation guide](https://wiki.archlinux.org/title/Installation_guide). Identify the internal disk again on this PC. The device path you used to make the stick belongs to the other system.

## Where did it stop?

- If the app refuses the drive, check the reason and rescan. If you moved the stick, prepare a new preview. Don't reuse a path from an earlier scan.
- A failed read-back leaves the copy in doubt. Try a direct port and a known-good stick before making another copy. Leave the suspect one out of the boot menu.
- If the PC skips the stick, check USB boot support and try another port. For a firmware security warning, check the Arch instructions for your boot mode before changing any settings.
- If you saw the installer but the installed system won't start after removing the stick, check the internal disk's boot entry and the boot mode used during installation. Rewriting the USB won't repair that entry.

[Arch Linux downloads and signatures](https://archlinux.org/download/) | [Cyber Controller OS catalog](https://github.com/LxveAce/cyber-controller/blob/dev/src/config/os_catalog.json)
