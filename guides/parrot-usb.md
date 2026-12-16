# Prepare a Parrot OS Security USB stick

The image preview and write controls are in development for 2.1. You won't find them in 2.0.1.

Parrot's **Parrot OS Security** entry uses the amd64 Security ISO for x86-64 PCs. The Home edition can have the same version and a different hash.

Use the security tools only on systems you own or have explicit permission to test. A session started from USB can still change files on disks you open.

## Set the stick aside

Writing erases every partition. Back up the stick and unplug other drives, including external SSDs. Use a stick smaller than 256 GiB with room for the ISO.

## Prepare the image

1. On the computer with the stick, open **Device > Software OS** and select **Parrot OS Security**.
2. For an online lookup use **Download latest available release**. If lookup fails, check whether the app picked the pinned release. **Download pinned release** also needs a connection.
3. If you've already verified a copy of the pinned version, choose **Local image (offline)**. Enter the full local path to the `.iso`. Leave room for a second copy on this computer.
4. Click **Rescan**. Choose **Target drive** by model and size. Use **Prepare image** to review the copy before writing.

## Check the exact filename

Look up the exact Security amd64 filename in the SHA-256 section of `signed-hashes.txt`. Parrot signs the list. The catalog has no separate signature per ISO.

Compare **Release**, **Image** and **SHA-256** with the list. Verify the list with the project's key. Offline preparation checks only the pinned hash. For **Unverified** or any mismatch, use **Discard preview** and investigate.

## Write and check the result

The preview expires after 15 minutes. Check **Target** again, including volume names. When you're sure you can lose everything there, tick the erase acknowledgement and choose **Write image to reviewed drive**. The write can't be cancelled here. If progress disappears, use **Check status** before doing anything else.

Wait for **image written and read back**. If read-back fails, check the stick and USB connection before retrying. Otherwise eject it, select it in the PC's boot menu and check that Parrot starts before changing internal storage.

[Parrot project](https://parrotsec.org/) | [Cyber Controller OS catalog](https://github.com/LxveAce/cyber-controller/blob/dev/src/config/os_catalog.json)
