# Before you start

[Guide index](../README.md) | [Support levels](support-levels.md) | [Troubleshoot setup](setup-troubleshooting.md)

Start with the task you need to complete and the exact hardware you already have. A firmware name alone does not identify a compatible board or installation method.

Use the preparation checks below only when the selected guide documents a route for your exact equipment. Otherwise, stop at identification and consult the official upstream documentation.

## Record the starting state

Write down the following before you change a device:

- Board manufacturer, model, revision, and radio-band variant.
- Existing firmware version and the application version you will use.
- Computer operating system and the device's port or removable-drive identity.
- The guide revision, upstream release, and selected image filename.
- Where your configuration backup is stored, if the device supports one.

Keep private keys and credentials out of screenshots, shared logs, and issue reports. A configuration export may contain both.

## Choose the matching route

Open the guide for your project and read its hardware and verification limits before following the steps. If it does not name your board revision, stop at identification and consult the official upstream board documentation.

Different routes have different prerequisites:

| Route | Check before continuing |
| --- | --- |
| USB serial | A known data cable, the correct bridge driver when needed, and exclusive access to the port. |
| UF2 | The exact board's bootloader instructions and the correct device volume. ESP32 image offsets do not apply. |
| microSD or USB image | The removable drive's model and capacity. Writing an image replaces data on the selected target. |
| Vendor application | The official tool and the package format it accepts for your exact device. |
| Radio device | The correct antenna, power arrangement, hardware band, and applicable regional rules. |

Don't copy a pin map, battery connector, flash offset, or boot-button sequence from another board because the chips look similar.

## Check one result at a time

First confirm that the computer identifies the device. Then confirm the selected image and version. After installation, check that the client or device reports the expected model and version before trying a project feature.

If a step fails, preserve the error and use [Troubleshoot a stalled setup](setup-troubleshooting.md#choose-one-check) to choose one prerequisite to check. Repeated erasing or changing several settings at once makes the cause harder to identify.

For a support report, use the [redacted report template](setup-troubleshooting.md#prepare-a-redacted-report). Include the exact guide link, board revision, software versions, failed step, expected result, actual result, and a redacted log. Report what you observed. A successful download or test suite is not evidence that a radio, display, or attached module works.

## Read the current evidence

Look for the named product, cited upstream or manufacturer sources, and the limits of those checks. If a guide omits the evidence for a claim, treat that claim as unverified. Review dates describe a source snapshot, not a guarantee about a later release or a physical device. Read the [support levels](support-levels.md) and the selected guide's cited sources and verification limits, wherever they appear in that guide, before relying on a device claim.
