# BW16 Deauther and the Realtek tool message

This guide follows the development version for 2.1. Some controls shown here are missing in 2.0.1.

The BW16 is a Realtek board. Cyber Controller's **BW16 Deauther (RTL8720DN)** entry refers to the precompiled Vampire Deauther bundle distributed by vampel. The board can look much like an ESP32 development kit, right down to the USB connector. The programming tools and firmware aren't interchangeable.

**CONTROLLED-LAB-ONLY WARNING**

Deauth disconnects Wi-Fi clients. Beacon spam transmits unwanted announcements. Cyber Controller marks these functions **lab-only**. Work only in an authorized, controlled lab where you have explicit permission for the equipment and networks involved. A serial connection doesn't confine the effects of a radio transmission.

## Establish which board you have

Look for the full RTL8720DN part number on the module or in the maker's documentation. The profile describes a BW16 with 2 MB of flash. A listing that says only RTL8720 leaves the exact part uncertain. If you're replacing an existing unit, compare the carrier board revision as well as the radio module.

A USB development board may include a serial bridge. A bare module doesn't give you that connector or necessarily a regulated supply. Check the board's schematic before attaching a separate adapter. The UART uses 3.3 V logic. Never put 5 V on its signal pins. If you suspect a voltage mistake, leave power off and have the board checked.

For an existing installation, save the version and export any settings you need using the installed firmware's own facilities. The Firmware page doesn't save a recovery copy for you.

## Separate the computer check from the firmware check

Open **Device > Dashboard** and look under **Devices**. On an authorized bench with an idle board, click **Scan Ports** and compare the result with the operating system's device list. A port can identify the USB adapter even when the module itself hasn't answered.

If there's no new entry, check for a charge-only cable first. A CP210x, CH340 or FTDI adapter needs the matching driver. Identify the bridge before installing anything. If the operating system sees it but reports access denied, check which program owns the port and, on Linux, which group has permission to open it.

Now open **Device > Firmware**, set **All categories** and search for **BW16**. Read the full name. The BlueJammer controller uses the same chip family for a different purpose. Its release is not a recovery image for a Vampire board.

The app checks separately for the **Realtek AmebaD ImageTool**. If the Deauther row appears under **Not available from this workspace**, read the reason printed alongside it. A missing host tool explains why there's no **Flash** button even though the board appears under Devices.

On Windows, **Tools** can report a separate result for `cygwin1.dll`. Finding ImageTool alone doesn't establish that its runtime is present. **Capabilities** lists serial commands and says "Console commands. No screen mirror."

## Reading a previous installation log

An ImageTool error needs a little context. Keep the line before the error as well as the last line.

- A missing program message concerns the host. If a Windows log mentions a missing runtime library, record its name. Don't download individual DLLs from an unfamiliar site.
- A SHA-256 mismatch concerns a downloaded part of the bundle. Record the release and filename. Leave the file unused. Changing the serial rate can't change the digest.
- A synchronization timeout means the tool couldn't establish the expected exchange. A carrier may expose more than one UART. Check the carrier documentation rather than shorting pins based on a photo of a different BW16.
- If the write started and communication stopped, wait for the tool to finish. **Write may have happened** means the previous installation is uncertain. Save the output before considering recovery. Even **Tool finished. Board contents unverified** only tells you that the program finished without reporting an error.

## What a running board can report

For an existing, authorized device session, **Device > Dashboard > Serial Terminal** shows the board's text. The profile lists 115200 for serial output. If the text is unreadable, compare the installed firmware's monitor speed with **Settings > Serial Defaults**. The separate Flash baud setting is for transfers.

Cyber Controller recognizes Vampire status lines such as `[SYS]` and `[ERROR]`. In **Operate > Console**, check the selected port and the firmware shown beside **Commands**. A generic port name or a single **OK** doesn't establish which build is installed. Keep network names and addresses out of a support report.

vampel distributes the binaries through an MIT-licensed repository. The related [RTL8720dn-Deauther by tesa-klebeband](https://github.com/tesa-klebeband/RTL8720dn-Deauther) uses GPL-3.0. Check the distribution terms for the particular files you have.

[Vampire Deauther by vampel](https://github.com/vampel/vampel.github.io) | [rtl8720.json](https://github.com/LxveAce/cyber-controller/blob/dev/src/config/profiles/rtl8720.json)
