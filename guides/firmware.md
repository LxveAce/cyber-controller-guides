# Choose firmware and keep a way back

Version 2.1 is still in development. In 2.0.1 you won't see the controls for comparing builds, making backups or queuing jobs.

If the board starts, write down the version it reports and save its settings. Back up the removable card separately. Even a complete copy of the chip leaves out the card.

## Check the board without changing it

1. Connect one board with a USB data cable. In **Device > Dashboard**, click **Scan Ports** and select the port that appeared.
2. Once the board is idle, use **Read board** under **Selected Device** on an ESP board. This disconnects the app from the port and reads the chip and flash capacity. Save the result.
3. Compare the chip with the module marking. Check the display and board revision separately. Two screens can share a chip and need different firmware.

**Detect CYD panel** replaces the running firmware with a probe. Even if it finds no display, you'll need a working image to put back. **Erase board** asks separately before erasing everything. Leave both controls alone when checking capacity.

## Find a matching release

Open **Device > Firmware** and use **Scan** under **Target Port** if necessary. Select the port and check the target text. Leave the board plugged in and close any idle serial monitor. If the tool finds its own device, read the note beside **Flash**. Selecting a serial port won't direct that tool to a particular board.

Set **All categories** and search for the project. Open **Capabilities** to see what the app supports. **Tools** lists requirements. Where offered, **Run local version check** runs a program on this computer. A missing program and a missing release need different fixes. Read the reason under **Not available from this workspace** before installing anything.

On an available row, open **Find and compare builds**. Search inside the list by board or chip. Compare the language and mode, then click **Choose**. Check the selected filename again after filtering. A selection stays visible even when it falls outside the filter.

If the lookup failed, the page can still show an earlier list. Read the error and wait until the stated time before **Retry lookup**. With **No build chosen**, the app can use a sole match if its checks allow it. If the chip check narrows the list, choose again. The app can't tell which screen you bought from a chip reply.

## Decide how much to replace

The esptool rows have a **Flash mode** choice.

- **Profile setting** follows the project's rules. Some profiles erase the whole chip.
- **App only** uses the existing partition table and leaves boot files in place. A profile that requires an erase can refuse it. A new app can still change or lose your settings.
- **Full boot chain** requests boot files as well as the app. This can replace the layout and erase user data. Missing boot files can stop the job.

If you're unsure which fits, check the project's guide before continuing. Don't switch to a full write just to get past an error.

## Save the flash before it changes

For an individual serial esptool flash, select **Back up this board before flashing** on this computer with remote access off. Check that the confirmation includes the backup. If the backup fails or the size is unknown, the app stops before flashing. Look for **Backup saved** in **Flash output** and keep the name private.

To inspect a copy before deciding whether to write, use **Board backups** instead. Select **Target Port**, enter a **Backup label** and click **Make backup**. Wait for completion, then use **Refresh** and **Check SHA-256** on the saved row. A matching hash tells you the copy hasn't changed. If the app estimated the capacity, it may have missed part of the chip. Don't rely on that copy for recovery.

A backup can contain passwords and keys. Keep it private. **Restore to selected board** overwrites the destination. Use a compatible copy and check the backup name, size and port before confirming. Wait for the restore result and check the verification line separately. If progress disappears, check the board before retrying.

## Follow one write or a queue

Click **Flash** on the matching row. Review the port, mode and overwrite warning before accepting. For Marauder, **Prepare this flash** asks first. **Continue with ordinary flash** goes to the write review. **Show setup preparation steps** only explains how to prepare a Dead Man's Switch bundle. A bundle by itself gives the board no protection.

For several serial boards, make the backups separately first. **Firmware queue** remembers the build and mode. It doesn't remember whether you checked the backup box. For each job, select the port, choose the build on the project row and select that project under **Firmware queue**. Click **Add selected port and firmware**. Check the order with **Up** and **Down** before **Flash queue**. Jobs run one at a time.

Keep the cable in place. **Request safe stop** asks the queue to pause at a safe point. An individual job's **Cancel** can also leave a write running. Wait for the final result for that job. **STOP ALL** concerns connected boards' operations and doesn't cancel a flash.

## Check the result and keep the right file

**Nothing was written** lets you fix the reported issue before trying again. With **Write may have happened**, check which version boots before doing anything else. [What support means](../docs/support-levels.md) explains the other results.

**Kept downloads** lists copies for later use. Look at the release and age when the app falls back to a saved build. **Firmware updates > Check for updates** asks GitHub about kept releases. The old Firmware Vault folder in Settings doesn't supply these files. For your own binary, use [Your firmware files](custom-local-bin.md).

[Cyber Controller firmware controls](https://github.com/LxveAce/cyber-controller/blob/dev/src/ui/web/templates/views/device-fw.html)
