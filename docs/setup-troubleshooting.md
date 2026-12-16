# When setup stops

The job history and diagnostics preview described here are in development for 2.1. You won't find these controls in 2.0.1.

If a write might still be running, leave the device connected. A progress bar that hasn't moved can't tell you whether the write started. Save the exact message and note the last step that worked.

## Find the first thing that went wrong

Open **Device > Dashboard > Home** and click **Refresh**. Look under **Active work** to see which job is using the port. **Fault history** separates **This tab** from **Launcher**. If **Startup recovery** reports a drive problem, use **Review drive files** to check what's there before resuming anything. For a possible transmission, [check the board directly and read the stop results](../guides/board-warnings.md).

**No port appears.** In **Device > Dashboard**, click **Scan Ports**. For an idle board, try a known USB data cable. Check whether the operating system sees the USB bridge and whether it needs a driver. If the port never appears, stop before any write.

**The port is busy.** Check which program has it open. If the Dashboard connection is idle, select that row and click **Disconnect**. Close an idle serial monitor. For an access error, check your account's port permissions.

**The firmware is missing.** Reset the category to **All categories**. Search for part of the project name. Read the reason under **Not available from this workspace**. Open **Tools** for a missing program. If the release lookup failed, the list on screen may be from an earlier search. Read the error before you click **Retry lookup**. If a build is missing, compare the publisher's release with your board revision. Keep the release URL and asset name. Never substitute the nearest build.

**The board didn't answer.** Read **Flash output** first. If the app reports **Nothing was written**, check **Download mode help** against your board's own instructions. Don't borrow a button sequence from another model.

**The backup failed.** For **Back up this board before flashing**, work locally with remote access off. If the capacity is unknown, the app stops before writing. A separate backup with an estimated size may be incomplete even if **Check SHA-256** succeeds. Save the error message. Check the board's capacity before you rely on that copy.

**The digest differs.** Stop. Verify the exact file and release against the publisher's checksum. If you still can't establish a match, don't write the image.

**The app can't confirm the write.** If you see **Write may have happened**, the app can't tell you what's on the board. Save the log. Once the tool has finished, check the device's own version if you can. Don't erase it to find out what happened.

Change one thing at a time. Repeat the identification check that failed before considering a new write.

## Prepare a redacted report

Under **Settings > Diagnostics report**, click **Preview report**. The app leaves out notes and logs. Read the full report on this computer before you tick the privacy confirmation. You'll see **Copy report** and **Save report**. **Open GitHub issue form** opens a blank form. Anything you add there can become public.

To see the order of events, open **Settings > Activity Log > Review export**. Check that redacted preview separately. For a short report, copy the fields below. Use `unknown` where you couldn't see a result.

```text
Guide link and revision
Computer OS and Cyber Controller version
Board, revision and radio band
Firmware version reported by the device
Public release page and filename
Last step that worked
Step that stopped
Expected result
Observed result and exact error
One check you tried and what changed
Short log excerpt with private details removed
```

Strip passwords, tokens, private keys and signed URLs. Check for personal paths, device addresses, network names and locations. Don't attach a configuration export or raw capture.

If an instruction is wrong, search the [guide issues](https://github.com/LxveAce/cyber-controller-guides/issues) for it. For an app or firmware fault, use that project's reporting channel. Keep sensitive reports private.

[Guide index](../README.md)
