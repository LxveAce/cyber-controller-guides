# What does support mean here?

The coverage and write results here follow development for 2.1. The labels differ in 2.0.1.

Consider a Cardputer and a Cardputer ADV. Both can report an ESP32-S3. A successful chip check still leaves you with a choice of display builds.

## Before a write

A **profile** names the firmware and the boards the app knows about. A row can appear even when the workspace can't install it. The source-only message describes how the app classifies that profile. The publisher may have changed its releases since then.

Open **Capabilities** on the firmware row. **Profile only** means the list has no dedicated driver entry. **Partial** can mean a serial monitor, a report parser or part of a menu. Read **Interface** and **Device view** to find out which. **Tools** checks a separate question about the programs on this computer.

If the app says **Not proven on real hardware yet.**, take that warning literally. No badge is no guarantee either. A manual firmware selection can say **Chosen by you, not proven**. Even **Proven by Identify** describes identification on a connection. It doesn't test the next file you choose to install.

A **build** is a particular file or part of an archive. Check the exact release and board revision. A version tag alone doesn't tell you whether the publisher attached a suitable file.

A **checksum** tells you whether the bytes match a reference. The source of that reference matters. If an OS download reports that its signature wasn't verified, check it against the publisher's instructions before continuing.

## After a write

**Flashed** means the app reports a successful write. **Flashed and verified** also means the tool verified the written regions. Neither result tests your display or radio.

**Tool finished. Board contents unverified** reports that the external tool ended without reporting an error. **File copied. Board acceptance unknown** means a copy finished. Check the version on the board after it starts. With **Write may have happened**, check the device before retrying.

A saved backup's SHA-256 checks the copy. An estimate of flash capacity can leave out data beyond that estimate. For a USB image, read-back compares the data on the stick with the image. You still need to check whether the intended computer boots it.

A device test should name the board revision, the versions involved and what someone observed. Unless a guide records that test, treat it as a description of the source. A passing software test doesn't establish a hardware result.

## Reading offline

The Markdown in `guides/` is the source for the PDFs. The date at the top of a PDF tells you when someone built that copy. Check the current [guide index](../README.md) before using an older copy with a new release.

[If setup stops](setup-troubleshooting.md)
