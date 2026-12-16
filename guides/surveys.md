# Record a survey and check the saved files

These Drive tools are part of the 2.1 development version. Version 2.0.1 doesn't include them.

Set up while parked. Survey only where you have permission. An active scan sends probe requests. Files can contain device addresses and a record of where you and other people have been. Before recording, check **Drive > Share** for **Automatic uploads** or **Manual uploads**. Don't assume a file will stay on this computer.

## Check sources and position

Open **Drive > Sources** and compare **Hardware** with the equipment you intend to use. A connected board can still have a stalled feed. Check **Receiver use** if another job might have the radio. Under **Host radios**, compare the readers listed with **Reader limit**. **Deep scan requested but off** means the request didn't give you a running service. An unchecked capacity is no evidence of a free reader.

In **Recording preferences**, review **Rows** and **Rows per part**. Choose **GPS source**. If you choose **NMEA**, check the port. Enter any names or addresses to ignore one per line. **Save preferences** applies recording changes to the next drive.

## Start and finish a session

1. Open **Drive > Session**. Give the session a recognizable name. Choose at least one source. **Connected boards** and **Scanner nodes** are separate choices. For Quartermaster, check [the saved boards and plan](quartermaster-node.md).
2. Click **Start drive**. If a check fails, read the reason and return to **Sources**. Check the live counts and GPS status. If **Unplaced** grows, look at the age and quality of the fix. You can have observations without usable locations.
3. Use **Stop and save** before disconnecting equipment. Wait for the result and check the saved parts. **Discard** asks to remove the local files permanently. It won't recall copies already sent elsewhere.

Under **Drive > Files > Session library**, expand the matching name and ID. Read the state and warnings before trusting a row count. **Download file** saves one file. Check for private data even if the file is in a format meant for sharing. Check each part's receipt before retrying an upload. **Resume**, where offered, returns you to an active session.

## Look inside a log without importing it

Under **Open a wardrive log**, enter the **Full local file path** on the computer running the app. Choose **Open log** for a WiGLE or ESP32-DIV CSV, Kismet NetXML or a Kismet database. Close Kismet first. This preview saves and uploads nothing.

The app accepts text files up to 16 MiB and databases up to 256 MiB. It rejects the entire log if it contains more than 5,000 unique points. Repeated sightings can share one point. Row numbers start at one after skipping headers and blank lines. Check rejected rows before explaining a gap in coverage.

The database reader checks up to 100,000 Wi-Fi rows and skips device records over 64 KiB.

For a WiGLE CSV, set **Nodes to plan for** and choose **Analyze WiGLE CSV**. Compare the network count with the number of mappable points. The channel plan is a suggestion. It doesn't change a board. With a valid Wi-Fi location, **Save KML**, **Save GPX** and **Save GeoJSON** produce local copies. Check names, addresses and coordinates before sharing one.

## Import a Quartermaster session

Under **Import Quartermaster files**, use **Choose files** or enter a **Local folder path** and click **Preview folder**. Compare valid and damaged rows. Check **Include** beside the files you want. Duplicates and unsupported files can be skipped. Put files with the same name in separate sessions.

If a file has changed since the previous import, check the difference before selecting **Save changed files in this new session**. Set **Session name** and click **Save selected as one session**. Check the local result in the library. This import doesn't upload the logs.

For a compatible handheld, **Handheld setup link** uses plain HTTP. Use only a trusted local network. Enter the device's IPv4 address and port and click **Connect**. Check the address before entering the PIN shown on your own handheld. **Unlock and list logs** shows what's available. Use **Preview import**, then review the rows as above. A file may still be growing. Use **Refresh logs** if necessary and **Disconnect** when finished.

## Compare two trips

In **Drive > Report**, use **Refresh sessions** if needed. Choose **Session A** and a **WiGLE part** or **Whole session**. Use **Read report**. A device limit warning means some counts are partial.

Choose **Compare with B** for a second trip and click **Compare sessions**. The Wi-Fi comparison uses whole sessions. Rates count first sightings in each band and use at least one minute. A shorter route or missing frequency data can change the comparison.

## Decide what leaves the computer

Use **Drive > Share** at this computer. **Services and keys** covers WiGLE, WDG Wars and Wardrift. Check the service before using **New key** and **Save key**. **Test** contacts the service. Test again after a key change because the last result can predate it. Keep keys out of screenshots. Wardrift has a separate account sign-in under **Statistics**.

1. Select only the intended **Send to** boxes. Under **Finished files**, enter one local path per line.
2. Click **Preview**. Check eligibility for every file and service. Leave out anything you don't have permission to share.
3. If the selection is right, click **Queue selected** and check the question before confirming. Queued files can still be waiting.
4. Read **Upload ledger**, including **Waiting files**, and check each service's reply. A duplicate differs from an authentication failure. Resolve the reason and check which files might be retried before using **Retry refusals**. **Refresh statistics** shows account totals. Use the file's receipt to check an individual transfer.

[Drive controls](https://github.com/LxveAce/cyber-controller/blob/dev/src/ui/web/static/drive_panel.js) | [Sharing](https://github.com/LxveAce/cyber-controller/blob/dev/src/ui/web/static/uploads_panel.js)
