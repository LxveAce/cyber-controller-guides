# BlueJammer-V2 on the firmware list

This guide follows the development version for 2.1. Some controls shown here are missing in 2.0.1.

**BW16 controller [LAB-ONLY / illegal to operate]**

EmenstaNougat's BlueJammer-V2 has separate firmware for a controller and a jamming engine. Both names appear when you look up the project. If you have a BW16 in a box of boards and you're trying to work out what someone installed, start with the label and any existing records. Leave the unit unpowered.

**ILLEGAL TRANSMISSION WARNING**

Jamming can interrupt critical communications. The app cites the FCC prohibition on willful interference under 47 U.S.C. 333. Owning the board or having permission to test a Wi-Fi network doesn't authorize interference. Keep the RF stage unpowered. Restrict study to an authorized, RF-shielded lab. Do not transmit.

## Why there are several matches for BW16

You can read the firmware list without connecting hardware. Open **Device > Firmware**, choose **All categories** and enter **BW16** in **Search firmware**.

Read the project name as well as the part number. The BlueJammer-V2 controller profile describes an Ai-Thinker BW16 with an RTL8720DN and 2 MB of flash. **BW16 Deauther (RTL8720DN)** is the separate Vampire project. A receipt saying only BW16 doesn't tell you which firmware, if any, a previous owner installed.

Change the search to **BlueJammer-V2**. The two matches now refer to different processors. The **ESP32 engine** profile belongs to the other side of the system. The shared release name doesn't make its files interchangeable with the BW16 files.

Both entries carry **illegal-tx**. You may see the label even under **Not available from this workspace**. The app displays the transmission warning independently of whether it finds the software required for a write.

**Capabilities** says "Control map only. No serial commands." It also says "No remote screen." The **Partial** label gives no assurance that the unit is safe to power.

## Interpreting the tool message

The BW16 uses Realtek's AmebaD tool family. The Firmware page can report a missing **Realtek AmebaD ImageTool** before any device is attached. That tells you about the computer where Cyber Controller runs. It can't establish whether the board is damaged.

The list also has no BlueJammer operating panel. A reference to a controller in a firmware name describes the part that runs the firmware. It doesn't mean you can open its controls from the row. A reference to a control map in older material likewise doesn't establish a current workspace page.

## If you're reviewing a previous attempt

Keep the original log private. Find the firmware name near the beginning, then look for the first error and the final status. These answer different questions.

**The tool couldn't start.** A missing executable, runtime or loader is a host-side issue. If the app reports **Nothing was written**, keep that result with the underlying message. It describes this attempt only. It says nothing about what was on the board beforehand.

**A file didn't match.** The controller profile records separate SHA-256 values for the bundle parts. A match for one part doesn't cover its neighbors. Keep the filename, release reference and mismatch text together. A change to one release asset can affect a single part. Don't substitute files from the similarly named BW16 project.

**The log ended during a write.** Don't infer success from an external tool closing. A timeout or lost connection can leave the state unknown. If the app says **Write may have happened**, record the outcome as uncertain. Preserve the last progress message and keep the unit out of service.

## What to keep with the board

Save the carrier revision, full part marking and original inventory or release record. If you already have a private configuration backup, store it separately from the log. Don't include access details, network names or private paths in a public report.

A network name alone can't establish which device is present. You don't need to join a setup network to check a catalog entry. If the question is about an outage, use the [incident report guide](jammer-detection.md) to review existing observations without creating more interference.

EmenstaNougat distributes precompiled, closed-source firmware. The guide license doesn't grant permission to redistribute the binaries.

[BlueJammer-V2 by EmenstaNougat](https://github.com/EmenstaNougat/BlueJammer-V2) | [bluejammer_bw16.json](https://github.com/LxveAce/cyber-controller/blob/dev/src/config/profiles/bluejammer_bw16.json)
