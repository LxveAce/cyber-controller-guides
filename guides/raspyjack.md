# RaspyJack on a Raspberry Pi

The SD card panel is in development for 2.1. It isn't in 2.0.1.

RaspyJack is a network testing toolkit by 7h30th3r0n3. It runs on Raspberry Pi OS and has a menu for a small LCD fitted to the Pi. If you came here with a blank card and a copy of the project, there's an important distinction between the two things you need. Raspberry Pi OS starts the computer. The RaspyJack installer expects that operating system to be there already.

RaspyJack includes tools for traffic interception and credential collection. Get explicit permission for physical access to the equipment and for the network test itself. Keep the Pi off other people's networks. If you're checking a secondhand unit, assume it could contain private records or start software you didn't configure.

## Check whether there's an image

1. Open **Device > Firmware**. Set the category to **All categories** so an earlier filter doesn't hide the row.
2. In **Search firmware**, type **RaspyJack**. Expand **Not available from this workspace** if you've collapsed it.
3. Read the message on the row.

> The app has no single image of this firmware to write, so there is nothing to flash.

The profile refers to an installation script for Raspberry Pi OS. A ZIP of the project files doesn't contain a ready-to-boot disk just because the download is called a release. Renaming that archive to end in `.img` won't turn it into one.

You can check the row without connecting the Pi. There's no missing port to find, and changing the serial speed won't help. The **Software OS** page lists operating systems for PCs. Its writer doesn't install RaspyJack. Don't try a PC image to see whether the reader works. A whole-drive write would replace every partition on the card.

Under **Device > Firmware**, the separate **SD card images** panel lists RaspyJack under **Image profile**. That entry alone doesn't establish a download. **No supported image release found** means the lookup found nothing the writer can use. A script and a bootable disk image aren't interchangeable.

## Check the parts you have

Before ordering a screen, make a note of the Pi model and the display board's exact part number. The Cyber Controller profile says Raspberry Pi with an LCD or GPIO HAT. That's the small board that sits on the Pi's header. It doesn't identify a particular screen controller or promise a working button layout.

For a kit, check whether the Pi comes with the header fitted and whether the enclosure leaves space above it. For a loose display, look for a revision on the back as well as the diagonal size on the front of the box. Two displays can fit the same connector and still need different software. Compare the controller name and pixel dimensions with the project's supported hardware before buying one.

Use a supply rated for your Pi with the display attached. A cable that works for charging may still be a poor choice for sustained use. If you're building a portable unit, keep the normal wall supply handy. It gives you a way to check whether a problem follows the battery setup.

## Preserve the working system

On an existing Pi, check the version of Raspberry Pi OS and compare it with the project's requirements. Take a private backup before changing the system. If you have a spare card, keep the working one labeled and separate. The card can hold more than software, including saved network settings and sensitive records.

If your computer offers to format a partition when you insert the card, decline. A computer that can't read a Linux filesystem can still overwrite it. Check the card's capacity in the system disk utility and make sure you're looking at the correct reader. If the card appears and disappears without being touched, try another reader before trusting it with a backup.

Cyber Controller can't run the installation script, choose display settings or confirm that the Pi started. Use the project's documentation for the version on your board. On a working unit the menu appears on the Pi's LCD. A row in the firmware catalog will look the same whether the Pi is running or sitting unpowered on the bench.

## A blank screen on an existing unit

First check whether the Pi itself starts. If you have a normal monitor and the right cable, use them to look for local startup messages. If the computer starts there, leave the card intact while you check the small display.

- **No light or picture.** Shut down and disconnect power before checking the header. Look for bent pins and a connector sitting a row out of place. Check the orientation against the display maker's drawing. Don't force the board down.
- **Light but no readable menu.** Compare the controller and resolution on the display with the configuration for that unit. A lit backlight only tells you that part of the display has power. Don't copy the pin assignments for a similar-looking HAT.
- **Picture works but the buttons don't.** Check whether the case is pressing a switch or keeping a button from moving. The screen and switches can use different connections. Verify both against the correct hardware revision.
- **Repeated restarts or freezes.** Start with the wall supply and remove optional peripherals while powered off. If a known-good system card has the same trouble, investigate power and hardware before rewriting anything.

For a support question, give the Pi revision, LCD part number and the last message you could read locally. Describe whether the regular monitor worked. Leave out network names, account details and any captured traffic. A photograph of the screen can reveal all of those.

RaspyJack by 7h30th3r0n3 uses the MIT license.

[RaspyJack](https://github.com/7h30th3r0n3/RaspyJack) | [raspyjack.json](https://github.com/LxveAce/cyber-controller/blob/dev/src/config/profiles/raspyjack.json)
