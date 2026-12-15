# When setup stops

Save the exact message and the last step that worked. If a write might still be running, leave the device connected. A silent progress bar doesn't tell you whether a write started.

## Find the first thing that went wrong

**No port appears.** In **Device > Dashboard**, click **Scan Ports**. For an idle board, try a known USB data cable. Check whether the operating system sees the USB bridge and whether it needs a driver. If the port never appears, stop before any write.

**The port is busy.** Check which program has it open. If the Dashboard connection is idle, select that row and click **Disconnect**. Close an idle serial monitor. For an access error, check your account's port permissions.

**The firmware is missing.** Reset the category to **All categories**. Search for part of the project name. Read the reason under **Not available from this workspace**. If a build is missing, compare the publisher's release with your board revision. Keep the release URL and asset name. Never substitute the nearest build.

**The board didn't answer.** Read **Flash output** first. If the app reports **Nothing was written**, check **Download mode help** against your board's own instructions. Don't borrow a button sequence from another model.

**The digest differs.** Stop. Verify the exact file and release against the publisher's checksum. If you still can't establish a match, don't write the image.

**The app can't confirm the write.** Treat **Write may have happened** as an unknown device state. Save the log. Once the tool has finished, check the device's own version if you can. Don't erase it to find out what happened.

Change one thing at a time. Repeat the identification check that failed before considering a new write.

## Prepare a redacted report

Copy the fields below. Use `unknown` where you couldn't see a result.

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

Search the [guide issues](https://github.com/LxveAce/cyber-controller-guides/issues) for a broken instruction. For an app or firmware fault, use that project's reporting channel. Keep sensitive reports private.

[Guide index](../README.md)
