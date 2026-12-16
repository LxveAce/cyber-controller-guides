# Looking for Kali on a Raspberry Pi?

This guide follows the development version for 2.1. Some controls shown here are missing in 2.0.1.

OffSec publishes ARM builds of Kali Linux for small computers, including Raspberry Pi boards. These are operating system images. The Pi starts from its own storage and runs Kali itself.

Before you buy a card reader or try another cable, check which Kali entry you're looking at. Cyber Controller lists two quite different things under the same project name.

## Find the Pi entry

Open **Device > Firmware**, leave **All categories** selected and type **Kali Linux ARM** into **Search firmware**. Look under **Not available from this workspace**. The line below the name explains why there's no **Flash** button.

> The app has no single image of this firmware to write, so there is nothing to flash.

The profile names Raspberry Pi (ARM64). Its download address leads to a directory of ARM images. The app doesn't pick a release or match a file in that directory to your board. You'll see the same message whether you have a microSD card inserted or an empty reader.

The **Kali Linux (Live)** choice on **Device > Software OS** is for amd64 PCs. That page can prepare and write a PC image. **SD card images** on **Device > Firmware** lists Pwnagotchi and RaspyJack only. Selecting a card reader there won't change the processor the image was built for. Leave the card alone if that's the only Kali choice you see.

## Match the image to the board

Read the full model and revision printed on the Pi. If it's in a case, check the original label or your order before taking it apart. Keep any letters and numbers after the family name. A guide for another Pi with a similar name can give you the wrong image.

Find that exact board in [Kali's ARM documentation](https://www.kali.org/docs/arm/). Compare the architecture and the image name against the project's [download choices](https://www.kali.org/get-kali/). Check the supported models for the release you're considering. If there's no clear match, stop before buying accessories for it.

Choose a microSD card with space for the expanded image and room for system updates. The compressed download size can be much smaller than the space the system needs on the card. Make sure your reader accepts that card and your computer can see it as storage. There's no serial driver to install for a card reader.

For a first start, a standard monitor and keyboard make it much easier to tell whether the Pi booted. Check the display connector on your revision before ordering an adapter. Use a supply rated for the board and any attached screen. If you're planning a portable build, try the bare board with its normal supply before adding a battery or touchscreen.

## If you already have a working card

Keep the original intact if you can. A spare card gives you a way to check the hardware without undoing your setup. **Writing an image replaces the entire card**, including partitions your usual computer might not show. Back up anything you need and check that the backup opens.

Follow the board-specific instructions from Kali for obtaining and verifying the image, writing the card and starting the Pi. Cyber Controller has no card picker for this profile and no Kali console in **Terminal**. Look at the Pi's own display for startup messages. Secure the accounts before connecting a new system to a network. Test only systems you own or have explicit permission to assess.

## Separate card problems from boot problems

**The computer can't see the card.** Check the reader in the operating system's disk utility. Try another USB port, then another reader. A request to format a card from a Linux system can mean that the computer doesn't recognize a partition. Decline the request if you need the contents.

**The writer couldn't verify the card.** Don't boot it. Check the original image against Kali's published verification information first. If the download checks out, try another reader or card. A write that reached the end can still have left unreadable blocks.

**The Pi restarts or the screen stays blank.** With power disconnected, check the card seating and display connection. Try a known-good supply and a regular monitor. If the original card starts on the same setup, compare the new image with the model printed on the Pi before changing the display configuration.

**You expected a remote login.** Check the local console first. A successful boot doesn't establish that remote access is enabled. Use the instructions for your specific image if the login screen differs from the one you expected. Rewriting the card would destroy any work already saved there.

Kali Linux by OffSec includes GPL software and packages under other licenses.

[Kali ARM downloads](https://kali.download/arm-images/) | [kali_arm.json](https://github.com/LxveAce/cyber-controller/blob/dev/src/config/profiles/kali_arm.json)
