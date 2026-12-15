# Put Tails on a USB stick

Tails is a live operating system for privacy that uses Tor for internet access. The Tails project publishes a USB image for amd64 PCs. Cyber Controller can help you put that image on a stick. The first test is whether it starts on the computer where you plan to use it.

**If your stick already holds Tails, pause here.** Writing a fresh image replaces the entire drive, including Persistent Storage. If you want to keep an existing setup, read the Tails project's upgrade instructions first. Check your backup before you risk the only copy.

## Before you plug in

Read the [Tails system requirements](https://tails.net/doc/about/requirements/) for your machine and the current minimum drive size. Check the processor as well as the memory. A computer sold as 64-bit could be an ARM device, which won't run this amd64 image.

Use a dedicated stick. Leave room for the files you plan to keep if you want Persistent Storage. You don't need to make partitions in advance. For this job the catalog uses a disk image ending in `.img`. Copying that file onto a formatted stick won't give you the same result as writing the image.

## From Software OS to the terminal

1. Insert the stick. Open **Device > Software OS**. Choose **Tails** under **Operating System**.
2. In **Target USB (removable)**, compare the drive name and capacity with the stick in your hand. If two entries look the same, safely remove the spare and click **Rescan**. Check that the expected one remains.
3. Click **Get flash command**. Read the line in **Log** beginning with `cyber-controller --flash-os tails --target`. Check the device at the end of the line. Getting the command doesn't write anything.
4. Run the line in a terminal on the computer holding the stick. Keep the confirmation prompt. If the shell can't find `cyber-controller`, check that you're in the environment where you installed the command.

## What did the command check?

The command asks for release information from Tails and looks for a detached OpenPGP signature for that image. If it couldn't find the latest release, you may see **using bundled version**. That refers to a saved catalog entry. Check the version against the Tails website before going further.

If the signature couldn't be verified, stop before you agree to erase the drive. Use the project's [download verification instructions](https://tails.net/install/download/). A matching SHA-256 checksum alone can't tell you who published the file. If the signature or checksum fails, don't use the image.

At **ERASE EVERYTHING**, read the drive's model, size and volume labels again. If the details match, type the device path as requested. Don't swap sticks, even for another of the same model. Wait for the read-back check and **Tails USB is ready** before ejecting the drive.

If you see **Drive selection refused**, note the reason and start with a fresh scan. If read-back fails, treat the stick as partly written. Try another USB port or a known-good stick before you try again.

## The first boot

Plug the stick into the destination computer before startup. Pick the USB device from the one-time boot menu. If the normal operating system starts instead, try a direct USB port and check whether the computer allows external boot. If the boot menu appears but the screen goes black afterward, record the last visible message. Consult [Install Tails](https://tails.net/install/) for that computer before changing firmware settings.

When Tails starts, check the keyboard layout before typing a passphrase. If you can reach the desktop but Tor won't connect, check the network connection in Tails. Rewriting a working stick won't fix a network sign-in problem.

Decide what you need to keep before you shut down. Read the project's [Persistent Storage guide](https://tails.net/doc/persistent_storage/) before relying on it. Anyone who finds the stick may see that the storage exists. Protect its passphrase. If it won't unlock, check the keyboard layout and spacing before trying again. Reimaging the drive would erase the data you're trying to recover.

A successful write says nothing about anonymity. Signing into a personal account can identify you to that service.

[Tails project](https://tails.net/) | [OS catalog](https://github.com/LxveAce/cyber-controller/blob/dev/src/config/os_catalog.json)
