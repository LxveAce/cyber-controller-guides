# Troubleshoot a stalled setup

[Before you start](start-here.md) | [Support levels](support-levels.md) | [Guide index](../README.md)

Use this page when preparation or an installation step stops. Finish with either a documented prerequisite corrected or a report that names the failed step and its evidence.

## Preserve the failed step

Stop at the first unexpected result. Save the exact error, the guide URL and revision, and the versions you actually observed.

Keep a copy of the current configuration if the documented route supports a backup. Treat exports as private until you have checked them for credentials. Repeated erasing, switching images, or changing several settings loses useful evidence.

If the guide does not document a route for your exact board, return to [Before you start](start-here.md#choose-the-matching-route). Resolve compatibility with the official upstream documentation before an installation retry.

## Choose one check

Match the symptom to one next check. These checks help locate a setup problem; they do not establish that a device or firmware works.

| What stopped | Next check | When to stop and report |
| --- | --- | --- |
| The guide or package does not name your board or software version. | Compare the exact model, revision and package with the publisher's documentation. | The matching route or required version is still unclear. |
| A download link fails or the named file is missing. | Open the publisher's release page linked by the guide. Check the exact release and asset name. | The asset is unavailable or the guide points to a different release. Record the URL and date. |
| A downloaded file fails the publisher's checksum check. | Discard the failed copy and repeat the download from the publisher. Compare with the checksum for that exact asset. | The new copy still differs, or no matching checksum is published. |
| The host application does not start or reports a missing prerequisite. | Read that release's operating-system and dependency requirements. Record the startup error. | The documented prerequisite is unavailable or the error remains. |
| The computer does not identify the expected device. | Recheck the guide's documented cable, driver and device-identification prerequisites. | Identification still fails. Preserve that result before any write step. |
| A port is busy or access is denied. | Identify the application holding the port. Close it only when it is idle and safe to stop. Check the documented host permissions. | If an operation is active or its state is unknown, leave it running and stop this retry. Otherwise report a persistent error or unclear permissions. |
| The reported model or version differs from the expected result. | Compare the actual report with the exact board and image selected. | The mismatch remains unexplained. Preserve both values instead of trying another image. |

Change one prerequisite at a time. Repeat only the guide's documented identification or preparation check, then record the result. If the guide does not distinguish that check from a write operation, stop and ask for clarification.

A corrected download, a visible port, or a successful startup is evidence for that stage only. Use the [support levels](support-levels.md) before describing the outcome as a working setup.

## Prepare a redacted report

Copy this template and replace each field. Use `unknown` for a version or result you could not observe.

```text
Guide URL and revision:
Last successful step and observed result:
Failed step or heading:
Computer operating system and version:
Application name and version:
Board manufacturer, model and revision:
Firmware version actually reported, or unknown:
Selected asset name and public publisher page, if applicable:
Expected result:
Actual result:
Exact error text, with secrets removed:
One prerequisite checked and its result:
Short redacted log excerpt:
```

Check every report field and attachment for passwords, tokens, private keys, private URL query values and personal paths. Use a public publisher page instead of a signed download URL. Replace private path segments with a clear placeholder such as `[redacted]`. Preserve the error wording and version information needed to understand the failure. Do not attach a full configuration export without checking its contents.

For a broken guide link or unclear instruction, search the [guide issue tracker](https://github.com/LxveAce/cyber-controller-guides/issues) for the same problem before opening a report. Include the guide URL and the template above. For an application or upstream package defect, use the issue tracker named by that project's documentation and identify the failed component.

GitHub's [issue instructions](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/creating-an-issue) explain how to submit a description and use a repository's available template. Check the project's contribution rules before posting.

## Resume from a known result

When a prerequisite is corrected, return to the exact failed step in the selected guide. Confirm its expected result before continuing. Keep the report if the result is still different or the route remains undocumented.

Continue with [Before you start](start-here.md#check-one-result-at-a-time), or return to the [evidence limits](support-levels.md).

The external issue destinations were checked on October 13, 2026. This page records a documentation review; it does not claim a physical-device test.
