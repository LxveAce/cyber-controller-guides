# Check the Pwnagotchi card warning

The SD card panel is in development for 2.1. It isn't in 2.0.1.

Pwnagotchi runs on a Raspberry Pi. A small display can show a face and activity on the device. Cyber Controller's profile points to the jayofelony fork of evilsocket's project. The firmware catalog and the card writer show different information about this project.

**Treat this as active radio equipment.** Pwnagotchi can send deauthentication frames that disconnect Wi-Fi clients and can collect handshakes. A board can do that without a command from your computer. Keep it powered off outside a controlled, authorized lab. Permission to collect traffic doesn't imply permission to test passwords. Protect any captures and keep them out of support requests.

## Check the row without powering up

Open **Device > Firmware** and leave **All categories** selected. Type **Pwnagotchi** in **Search firmware**. Under **Not available from this workspace**, you'll see the reason.

> Writing SD card images is not available in the workspace yet.

That message is out of date. The same page has a separate **SD card images** panel with Pwnagotchi under **Image profile**. A profile name doesn't guarantee a supported release. **Target Port** is for boards that use a serial connection. A microSD reader presents storage to your computer, so you won't find it by watching the port list.

**Device > Software OS** has a USB drive picker, but its images are for PCs. Don't choose one of those images as a test. A reader can show up as a drive even when the image you've chosen couldn't possibly boot on the Pi.

## Match the Pi and display separately

Check the full name printed on the board before looking at accessories. Cyber Controller names the Raspberry Pi Zero 2 W and groups the Pi 3, 4 and 5 together. That grouping doesn't establish that the same release runs on each one. A Zero W and a Zero 2 W are easy to confuse in a listing. Check the exact model against the fork's documentation.

If you have a display board that fits over the Pi's pins, find the revision printed on its back. Write it down before fitting the case. Two e-paper panels sold under the same size can use different controllers. Check the header on the Pi as well. A row of bare holes won't take a plug-on display on its own.

For a card, check the space needed for the uncompressed image and leave room for files. If you're keeping an existing unit, label its original card. A second card is easier to set aside than a second copy of an identity you forgot to save.

## Before changing an existing card

Save the unit's identity and configuration in a private backup. Check that you can read the backup before making changes. Keep any sensitive records separate and follow the retention rules for your lab. **Writing an image replaces the entire card.** A small partition visible on your desktop may be only part of what's on it.

If the computer asks to format the card, decline. Check whether the reader sees the expected capacity. If the card disconnects partway through a read, try a different port or reader before assuming the data is gone. If a write failed verification, don't boot that copy.

**Request safe stop** can't interrupt a write that's already underway. Keep the card connected through readback. **Readback verified. The card image matches.** means the bytes matched. It tells you nothing about whether the Pi will boot or what it might transmit.

Use the fork's documentation to check the first-start expectations for your release. Cyber Controller has no Pwnagotchi setup page or live status panel. You can't use a missing entry in **Terminal** to decide that the Pi failed to boot.

## What an existing unit can tell you

**The same face stays on the screen.** An e-paper panel can keep its last picture with the power off. That picture can't tell you whether the Pi is running, whether it's transmitting or whether it's safe to remove a card. Shut the system down cleanly before removing storage.

**The display is blank.** In an authorized lab, check the panel revision against the saved display setting. With power disconnected, inspect the connector and make sure the case hasn't lifted one end. Don't erase a working card to fix a loose connector.

**The computer sees no USB device.** Check the markings beside the sockets. A power-only input can run the board without providing a data connection. If you're checking the cable, use one known to transfer files. Whether the Pi presents a USB interface also depends on the installed system. The catalog can't tell you its address or login details.

**The Pi keeps restarting.** Compare the supply rating with the requirements for your exact board and accessories. If the trouble began after fitting a battery case, check the system with a known-good supply in the lab. Record the last local error before considering a replacement card.

The jayofelony fork builds on evilsocket's GPL-3.0 Pwnagotchi. Check the fork's own license before sharing an image.

[Pwnagotchi](https://github.com/jayofelony/pwnagotchi) | [pwnagotchi.json](https://github.com/LxveAce/cyber-controller/blob/dev/src/config/profiles/pwnagotchi.json)
