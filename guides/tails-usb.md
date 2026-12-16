# Put Tails on a USB stick

The image preview and write controls are in development for 2.1. You won't find them in 2.0.1.

Tails is a live operating system for privacy that uses Tor for internet access. The Tails project publishes a USB image for amd64 PCs. Cyber Controller can help you put that image on a stick. The first test is whether it starts on the computer where you plan to use it.

**If your stick already holds Tails, pause here.** Writing a fresh image replaces the entire drive, including Persistent Storage. If you want to keep an existing setup, read the Tails project's upgrade instructions first. Check your backup before you risk the only copy.

## Before you plug in

Read the [Tails system requirements](https://tails.net/doc/about/requirements/) for your machine and the current minimum drive size. Check the processor as well as the memory. A computer sold as 64-bit could be an ARM device, which won't run this amd64 image.

Use a dedicated stick. Leave room for the files you plan to keep if you want Persistent Storage. You don't need to make partitions in advance. For this job the catalog uses a disk image ending in `.img`. Copying that file onto a formatted stick won't give you the same result as writing the image.

## Prepare a copy on this computer

Open **Device > Software OS** and select **Tails**. Leave room on this computer for a copy of the image. Under **Image source**, choose **Download latest available release**. Check the version afterward because a failed lookup can leave you on the pinned release. Choosing **Download pinned release** still needs a network connection.

For an offline copy, choose **Local image (offline)** and enter the full path to the pinned `.img`. The app checks the pinned SHA-256 without checking the signature. You don't need the separate command offered for source installations.

Unplug other storage drives. Insert your stick and click **Rescan**. Under **Target drive** check the model, size and volumes. An external SSD can appear here. Drives of 256 GiB or more are excluded. Click **Prepare image** to see a preview without writing.

## What did the app check?

Check **Release** and **Image** against the download you wanted. Under **Verification**, look for a verified OpenPGP signature with the expected key. Tails publishes a detached signature for the USB image.

If the signature couldn't be verified, stop before you agree to erase the drive. Use the project's [download verification instructions](https://tails.net/install/download/). A matching SHA-256 checksum alone can't tell you who published the file. If the signature or checksum fails, don't use the image.

If you see **Unverified**, use **Discard preview** and resolve the missing checks. The preview expires after 15 minutes. Prepare it again if you need more time.

Compare **Target** with the stick once more before ticking the erase acknowledgement. **Write image to reviewed drive** replaces every volume. Don't swap drives, even for another of the same model. Once writing starts you can't cancel it here. Wait for **image written and read back** before ejecting.

If progress disappears, use **Check status**. If the app refuses the drive, note the reason and start with a fresh scan. If read-back fails, treat the stick as partly written. Try another USB port or a known-good stick before you try again.

## The first boot

Plug the stick into the destination computer before startup. Pick the USB device from the one-time boot menu. If the normal operating system starts instead, try a direct USB port and check whether the computer allows external boot. If the boot menu appears but the screen goes black afterward, record the last visible message. Consult [Install Tails](https://tails.net/install/) for that computer before changing firmware settings.

When Tails starts, check the keyboard layout before typing a passphrase. If you can reach the desktop but Tor won't connect, check the network connection in Tails. Rewriting a working stick won't fix a network sign-in problem.

Decide what you need to keep before you shut down. Read the project's [Persistent Storage guide](https://tails.net/doc/persistent_storage/) before relying on it. Anyone who finds the stick may see that the storage exists. Protect its passphrase. If it won't unlock, check the keyboard layout and spacing before trying again. Reimaging the drive would erase the data you're trying to recover.

A successful write says nothing about anonymity. Signing into a personal account can identify you to that service.

[Tails project](https://tails.net/) | [OS catalog](https://github.com/LxveAce/cyber-controller/blob/dev/src/config/os_catalog.json)
