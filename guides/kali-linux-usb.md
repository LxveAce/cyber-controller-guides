# Make a Kali Live USB for a PC

Kali Linux is OffSec's Debian-based distribution for security testing. Its Live image lets you start a session from a USB stick without installing Kali on the PC. You can still change files on any disk you open from that session. Keep backups, and work only on systems you own or have explicit permission to test.

## Is this the right Kali image?

Check the processor in the machine that will boot the stick. The **Kali Linux (Live)** entry in Cyber Controller uses the amd64 ISO for x86-64 PCs. If you're holding a Raspberry Pi card, stop here. The **Kali Linux ARM** entry belongs to a different catalog.

Pick a USB stick that holds the current ISO with space to spare. A fast drive helps because the computer will keep reading from it after startup. If you're planning to save work on the stick, allow extra space and read Kali's persistence instructions before choosing the size.

**Writing the Live image erases the whole USB drive.** Copy off all your files, including anything on a second partition. If you're replacing an earlier Live stick, include any saved session data in that backup. Disconnect drives you don't need for this job.

## Make the stick

1. Plug the stick into the computer running Cyber Controller. Open **Device > Software OS** and choose **Kali Linux (Live)** under **Operating System**.
2. Select the drive by name and capacity under **Target USB (removable)**. If you plugged it in after opening the page, click **Rescan**. Check the device path against the one shown by your operating system.
3. Click **Get flash command**. Find the line in **Log** beginning with `cyber-controller --flash-os kali --target`. The button prints a command. It leaves the stick alone.
4. Run that line in a local terminal on the same computer. Use a terminal where the `cyber-controller` command is installed. Writing directly to a disk requires the appropriate permissions. Leave the erase question enabled.

### Read the download messages

Kali signs a file called `SHA256SUMS`. The command looks up the Live amd64 filename in that list. With the signature available and GPG set up, it checks the list against Kali's signing key and compares the ISO with the digest for that filename.

If you see a note that the checksum matched but the signature wasn't verified, stop before the erase prompt. Follow [Kali's image verification instructions](https://www.kali.org/docs/introduction/download-images-securely/). Make sure the signature and checksum list belong together. A digest for the installer ISO won't match the Live ISO, even for the same release.

A failed lookup can leave you on a bundled release number. Check the version before you continue. If the mirror no longer has that file or the signed list doesn't include it, start again with current release information. Don't rename another ISO to fit.

### Confirm the device

Compare the drive details and volume names in **ERASE EVERYTHING** with your stick. Two blank sticks of the same size can look alike. If you can't tell them apart, abort, disconnect the spare and get a new command. Once you're certain, type the exact device path the prompt asks for.

Keep the drive in place while the command reads back the written bytes. Wait for **Kali Linux (Live) USB is ready**. If verification fails, don't boot the stick. Try another port or another drive after checking the source image.

## Start a Live session

Choose the stick in the PC's one-time boot menu, then choose the Live session. Reaching Kali's working environment shows that this PC can boot the image. If it starts the usual OS instead, check that USB boot is allowed and try a direct USB port. If a security warning or a blank screen appears, note whether it happened before or after the Kali menu. Check Kali's boot guidance for that release and machine.

The page has no persistence switch. If a file disappears on reboot, check how you started the session and whether you prepared storage for it. Follow [Kali's USB guide](https://www.kali.org/docs/usb/) for persistence and encryption. Try saving an unimportant file and opening it after a restart before trusting the setup with real work.

Kali Linux by OffSec includes packages under the GPL and other licenses.

[Kali downloads](https://www.kali.org/get-kali/) | [OS catalog](https://github.com/LxveAce/cyber-controller/blob/dev/src/config/os_catalog.json)
