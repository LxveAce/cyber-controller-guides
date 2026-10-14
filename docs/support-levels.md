# What a support claim means

[Guide index](../README.md) | [Before you start](start-here.md) | [Troubleshoot setup](setup-troubleshooting.md)

A profile, a successful software test, and a working physical device are different kinds of evidence. Read a claim at the level the evidence supports.

| Evidence | What it establishes | What remains unproven |
| --- | --- | --- |
| Listed in a profile | A source revision declares a board or installation route. | That a release contains the right image, the package exposes the route, or the hardware works. |
| Matched to an upstream release | The named release or asset exists at the recorded date. | That every archive member is suitable or was installed successfully. |
| Source checked | The cited implementation agrees with the described behavior. | Installed-package behavior and physical-device results. |
| Software tested | The recorded checks passed for an exact revision and environment. | Behavior outside those checks, including physical hardware. |
| Device tested | A recorded board and firmware combination produced the stated result. | Other revisions, modules, radio bands, operating systems, and field conditions. |

Unless a guide cites a specific physical test, treat its device claims as unverified on hardware. A guide's existence, title, image, or PDF does not imply that someone built and tested the setup.

A catalog entry records a source association. It does not, by itself, establish an installation path or a working device.

## Read version references carefully

A Git commit identifies source. A Git tag alone does not establish a published release or an installable image. Check the publisher's release record and the exact download separately. For example, [GitHub's release workflow](https://docs.github.com/en/repositories/releasing-projects-on-github/managing-releases-in-a-repository) accepts existing tags and makes binary attachments optional. A date records when a changing page was checked. None replaces the firmware version reported by the device you are using.

For an installation decision, match the board revision, selected image, firmware release, and application version. Recheck upstream instructions when any of those change.

## Use text as the maintained source

The files in `guides/` contain the guide text. PDFs are derived reading copies. Check that a PDF includes the same source date and scope as the current text before using it offline. A PDF build date alone does not establish that its claims were reviewed on that date.

Keep diagrams with text that names their assumptions. A drawing of a connector does not establish its voltage, polarity, pinout, or compatibility with your board.
