# Check a board after STOP ALL

The per-board results and pending stops described here are in development for 2.1. You won't find them in 2.0.1.

**Press STOP ALL if you need to stop connected boards.** The button at the top sends the request immediately without a confirmation question. Check the equipment directly. If transmission may still be active, use the board's own stop control or remove power when safe. A battery can keep it running after you disconnect USB.

## Read each port's result

Match each row to a board in front of you. The list shows only connected boards. If a board disconnected before the request, the app sent it nothing.

- **Sent** means the app wrote every stop line. The warning reads, "The app cannot tell from that whether the board stopped."
- **Owed, not sent** means another action holds the port. The app will try when the port becomes free unless the board disconnects or you withdraw the request. Check the later result. **Withdraw** cancels the pending request. It sends nothing.
- **Not sent, port held** means the wait ended without a write. Check the board and request the stop again. **Already being sent** means an earlier request is still in progress.
- Check the equipment directly if you see **Partly written**, **Failed** or **Not known**. A lost connection can leave you without a result.
- **Held back** can mean the app suspects a Dead Man's Switch prompt. **Skipped** can mean an unknown firmware, a missing stop command, a locked board, an active flash or a board behind a node. Read the reason. Don't send test commands to a password prompt.

Pressing **STOP ALL** again sends a new request to each connected board unless the app is still sending the previous one. **Hide** closes the results panel. Disconnecting or disarming alone doesn't stop a running operation.

## Follow a warning across a reconnect

In **Device > Dashboard**, select the port under **Devices**. Check **Selected Device** against the physical board. If the app shows **Previously reported details**, you may be reading an earlier reply. The same port can be reused by a different board.

Look for **Started by this app** and the start time in UTC. The note can also tell you that the app sent a stop request but never got confirmation. Even **SAFE** can be the last thing the board reported before the work began. Check both the note and the board. Warnings can survive a reconnect. Restarting the app can lose them.

Use **I've checked this board. Put aside this note.** only after checking the equipment. The confirmation says, "This only removes the note. It sends nothing to the board and does not stop anything." The app records the dismissal.

## Check what happened earlier

Open **Settings > Activity Log**. Switch to **Pro** with **Ctrl+M** if needed. Click **Refresh** and look for the port and time. The view shows the latest 200 records. Use **Check the chain** to verify the links between records. Even an intact log can't prove the board acted on a command.

For a separate count, open **Current session activity** and choose **Read session activity**. The app counts a completed write for each board in a broadcast and keeps the source of the last 64 writes in memory. Those counts tell you what left this computer. They reset when you restart the app.

Use **Review export** before **Download JSON**. Check the redacted text for private details. Application faults have their own history under **Device > Dashboard > Home**.

## If a write is still running

**STOP ALL** doesn't cancel a firmware or disk write. Check **Active work** and return to the job's own page. Use **Request safe stop** where offered and wait for the final result. Don't unplug storage during readback. When you close the desktop app, choose **Keep the app open** or **Close when this work is safe to leave**. Forcing an exit risks an incomplete write.

[Stop results](https://github.com/LxveAce/cyber-controller/blob/dev/src/ui/web/static/stop_all.js) | [Activity log](https://github.com/LxveAce/cyber-controller/blob/dev/src/ui/web/static/activity_log.js)
