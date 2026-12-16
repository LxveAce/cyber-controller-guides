# Make a Kali Live USB for a PC

The image preview and write controls are in development for 2.1. You won't find them in 2.0.1.

Kali Linux is OffSec's Debian-based distribution for security testing. Its Live image lets you start a session from a USB stick without installing Kali on the PC. You can still change files on any disk you open from that session. Keep backups, and work only on systems you own or have explicit permission to test.

## Is this the right Kali image?

Check the processor in the machine that will boot the stick. The **Kali Linux (Live)** entry in Cyber Controller uses the amd64 ISO for x86-64 PCs. If you're holding a Raspberry Pi card, stop here. The **Kali Linux ARM** entry belongs to a different catalog.

Pick a USB stick that holds the current ISO with space to spare. A fast drive helps because the computer will keep reading from it after startup. If you're planning to save work on the stick, allow extra space and read Kali's persistence instructions before choosing the size.

**Writing the Live image erases the whole USB drive.** Copy off all your files, including anything on a second partition. If you're replacing an earlier Live stick, include any saved session data in that backup. Disconnect drives you don't need for this job.

## Prepare the Live ISO

1. On the computer with the stick, open **Device > Software OS**. Choose **Kali Linux (Live)**.
2. Check **Image source**. **Download latest available release** looks up the current release. **Download pinned release** fetches the catalog version. If you already have that version, choose **Local image (offline)** and enter the full path to the matching `.iso`. Allow space for another copy.
3. Click **Rescan** and choose **Target drive** by model and capacity. USB storage can include external SSDs. The writer requires a drive smaller than 256 GiB.
4. Click **Prepare image** and read the preview. This leaves the stick alone. The separate **Get flash command for source installs** option is for terminal use and asks for the drive separately.

### Read the verification result

Kali signs a file called `SHA256SUMS`. The online check looks up the Live amd64 filename in that list. With the signature available and GPG set up, it checks the list against Kali's signing key and compares the ISO with the digest for that filename.

Offline preparation checks the pinned SHA-256 only. If **Verification** gives you only a checksum match, stop before agreeing to erase the drive. Follow [Kali's image verification instructions](https://www.kali.org/docs/introduction/download-images-securely/). Make sure the signature and checksum list belong together. A digest for the installer ISO won't match the Live ISO, even for the same release.

A failed lookup can leave you on a bundled release number. Check the version before you continue. If the mirror no longer has that file or the signed list doesn't include it, start again with current release information. Don't rename another ISO to fit.

### Confirm the device

Compare **Release** and **Image** with the version you meant to use. Recheck **Target** against the stick's model, capacity and volume names. Two blank sticks of the same size can look alike. Use **Discard preview** if you can't tell them apart or if the image is **Unverified**. Disconnect the spare before rescanning. A preview expires after 15 minutes.

When you're sure, acknowledge the erase warning and choose **Write image to reviewed drive**. You can't cancel during the write. Leave the drive connected through **image written and read back**. Use **Check status** if the page loses progress. Don't boot an incomplete stick. Check the source image and try another port or drive if read-back keeps failing.

## Start a Live session

Choose the stick in the PC's one-time boot menu, then choose the Live session. Reaching Kali's working environment shows that this PC can boot the image. If it starts the usual OS instead, check that USB boot is allowed and try a direct USB port. If a security warning or a blank screen appears, note whether it happened before or after the Kali menu. Check Kali's boot guidance for that release and machine.

The page has no persistence switch. If a file disappears on reboot, check how you started the session and whether you prepared storage for it. Follow [Kali's USB guide](https://www.kali.org/docs/usb/) for persistence and encryption. Try saving an unimportant file and opening it after a restart before trusting the setup with real work.

Kali Linux by OffSec includes packages under the GPL and other licenses.

[Kali downloads](https://www.kali.org/get-kali/) | [OS catalog](https://github.com/LxveAce/cyber-controller/blob/dev/src/config/os_catalog.json)
