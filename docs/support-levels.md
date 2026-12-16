# What does support mean here?

These labels describe device support and write results in the 2.1 development version. You'll see different labels in 2.0.1.

A Cardputer and a Cardputer ADV can both report an ESP32-S3. Even if the chip check passes, you still need to choose the build for your display.

## Before a write

A **profile** names the firmware and the boards the app knows about. A row can appear even when the workspace can't install it. The source-only message describes how the app classifies that profile. The publisher may have changed its releases since then.

Open **Capabilities** on the firmware row. **Profile only** means the list has no dedicated driver entry. **Partial** can mean a serial monitor, a report parser or part of a menu. Read **Interface** and **Device view** to find out which. **Tools** checks which programs you have on this computer.

Take the app at its word when it says **Not proven on real hardware yet.** A missing badge gives you no guarantee either. If you select the firmware by hand, you may see **Chosen by you, not proven**. **Proven by Identify** tells you what the app identified on that connection. It says nothing about the next file you install.

A **build** is a particular file or part of an archive. Check the exact release and board revision. A version tag alone doesn't tell you whether the publisher attached a suitable file.

A **checksum** tells you whether the bytes match a reference. The source of that reference matters. If an OS download reports that its signature wasn't verified, check it against the publisher's instructions before continuing.

## After a write

**Flashed** means the app reports a successful write. **Flashed and verified** also means the tool verified the written regions. Neither result tests your display or radio.

**Tool finished. Board contents unverified** means the external tool finished without reporting an error. **File copied. Board acceptance unknown** confirms only that the copy finished. Check the version on the board after it starts. With **Write may have happened**, check the device before retrying.

A backup can pass its SHA-256 check and still be incomplete. If the app underestimated flash capacity, the copy can end before the data does. For a USB image, read-back compares the data on the stick with the image. You still need to check whether the intended computer boots it.

Look for a device test that names the board revision, lists the versions and says what the tester saw. Without that record, assume the guide describes the source. Passing software tests alone can't tell you whether the board worked.

## Reading offline

The Markdown in `guides/` is the source for the PDFs. The date at the top of a PDF tells you when someone built that copy. Check the current [guide index](../README.md) before using an older copy with a new release.

[If setup stops](setup-troubleshooting.md)
