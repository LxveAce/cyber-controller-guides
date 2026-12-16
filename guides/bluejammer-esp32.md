# Recognize the BlueJammer-V2 ESP32 entry

This guide follows the development version for 2.1. Some controls shown here are missing in 2.0.1.

**ESP32 engine [LAB-ONLY / illegal to operate]**

BlueJammer-V2 is EmenstaNougat's jamming project. The ESP32 runs the jamming side. A separate BW16 runs the controller. This guide covers what you can establish from Cyber Controller's catalog and an existing bench record with the hardware off.

**ILLEGAL TRANSMISSION WARNING**

Intentional interference can interrupt emergency communications as well as ordinary wireless devices. Cyber Controller marks this profile **illegal-tx** and cites 47 U.S.C. 333 and FCC rules. Don't transmit or power the RF stage. Limit study to a lawful, authorized, RF-shielded lab. A quiet display is no assurance that a device isn't transmitting.

## Check a board record against the profile

If you inherited an assembled unit, start with its paperwork. Look for the exact module designation, the board revision and the build recorded when it was last in service. Don't connect USB just to read a label. A data cable also supplies power, and a battery can keep a board running after you unplug it.

Open **Device > Firmware**. Select **All categories** and type **BlueJammer-V2**. Look at the part of the name after the project title.

The **ESP32 engine** profile names an ESP32-WROOM-32U with 4 MB of flash. A generic inventory entry saying ESP32 doesn't establish a match. Even the exact module name tells you nothing about which program is currently in its flash.

The **BW16 controller** entry describes a different processor and a different set of files. If an old report mentions Realtek ImageTool, check which row the writer was describing. An ImageTool message belongs with the Realtek side. Keep the two logs separate when both boards appear on the same work order.

Under **Capabilities**, the app says "Control map only. No serial commands." and "No remote screen." A blank view gives you no information about whether a transmitter is active. Keep the unit unpowered.

## What a release check can prove

The profile refers to precompiled files from release v0.2. It records the application separately from supporting files. A version number in the project title and a release tag aren't the same thing. Use the tag and filename when you compare a recorded download with the publisher's release.

Cyber Controller uses SHA-256 values to compare the files with the copies expected by the profile. If a digest differs, stop. Keep the mismatch message and the name of the affected file. A replacement file can have exactly the same name as the old one.

A matching digest answers a narrow question about the downloaded bytes. It doesn't verify a board's contents or tell you what the closed-source program will do at power-up. Keep the original package private and don't redistribute it on the strength of a matching hash.

## Read an existing log in order

**Before a transfer.** A release lookup error concerns the download source. A missing port means the host didn't have the expected serial connection. Neither proves a hardware fault. **Nothing was written** describes what Cyber Controller established about that particular attempt.

**During a transfer.** If the record stops at a percentage, keep the last complete line. A quiet progress bar doesn't establish that the operation finished. If you see **Write may have happened**, don't mark the device as either unchanged or successfully updated.

**After a transfer.** **Flashed** reports a write. **Flashed and verified** additionally records verification of the regions written. Neither establishes a working display, the state of the radio hardware or a safe first start.

## What about the old telemetry instructions?

The app has a [serial reader](https://github.com/LxveAce/cyber-controller/blob/dev/src/protocols/bluejammer.py) for informational messages. It defines no interactive command list for this firmware. A missing set of buttons in **Operate > Console** is consistent with that design.

If an earlier bench record contains startup or module status text, keep it with the version that produced it. No text, a blank OLED or an absent module report can't establish that the radio is off. Don't use those symptoms as a reason to power an unknown assembly again.

If you're documenting suspected interference, keep times and symptoms for the network owner or radio regulator. The [outage guide](jammer-detection.md) explains the limits of incident reports. Never reproduce the interference as a comparison test.

The project belongs to EmenstaNougat. Its closed-source binaries have separate distribution terms from these guides.

[BlueJammer-V2 by EmenstaNougat](https://github.com/EmenstaNougat/BlueJammer-V2) | [bluejammer_esp32.json](https://github.com/LxveAce/cyber-controller/blob/dev/src/config/profiles/bluejammer_esp32.json)
