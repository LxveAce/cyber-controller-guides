# Check a report after a wireless outage

The incident controls here follow the 2.1 development version. Some are missing from 2.0.1.

A dropped connection alone can't tell you whether someone jammed the radio. Before restarting everything, write down which of your devices lost service and when. Check whether a wired device on the same network still works. If the access point lost power or its internet connection went down, the explanation may be in the router log.

Compare those times with your equipment's usual reporting schedule. A sensor that reports every half hour will leave gaps even on a good day. If a service is critical, use a working wired connection or your site's backup plan while you investigate.

## What an incident file can tell you

Wi-Fi clients can lose their connection after receiving deauthentication frames even when signal strength looks fine. Interference can also make it hard for a receiver to read any frames at all. An incident log may help you spot the first problem. It can't measure the radio noise that was present during the outage.

If you have an AntiHunter export from equipment you're authorized to monitor, you can review it without connecting another board. Keep the original private. The browser sends the file to Cyber Controller for processing, so use an instance you trust.

1. Open **Hunt > Incidents** and choose the local `incidents.jsonl` file. Stay on the page while it loads. Leaving during an import can cancel it.
2. Check the byte count and file digest. They can help you tell two similarly named exports apart. Cyber Controller can't authenticate the source.
3. Read the coverage counts before filtering. Look for **TRUNCATED**. Even a file below the 2 MiB limit can have more than 10,000 lines. In that case the reader examines the first 10,000.
4. Under **Category**, choose **DEAUTH_FLOOD**. Use **Next** and **Prev** to page through matches. Note the line numbers of any records that might overlap the interruption.

The table keeps file order. **Claimed uptime** can start over when a device restarts, and **Claimed RTC** depends on the device clock. Compare both with a known time in your own logs. If you can't line the clocks up, say so in your notes.

## Why some lines seem to disappear

The counts above the table include every row in the report. The number beside the filters counts only the matches. Use **Search** for part of a status, category or reason. It ignores case and accepts up to 256 characters. Rejected rows can have a blank category. To check **Status** across the whole report, clear the search and set **Category** back to **all**.

- **unsupported** means the reader understood the record format but didn't recognize the event type.
- **malformed** means it couldn't accept the record. Check **Reason** and compare **Line** with the original file. A line over 16 KiB or an incomplete JSON object can cause this.
- **admitted** means the record passed the format and category checks. It doesn't establish what caused the outage.

If the page refuses an oversized file, request a smaller export covering the incident. Keep the original intact. Interference is still possible even if the reader admitted no events.

## Save what you need

**Preview full report** includes every row Cyber Controller processed, even those hidden by your filter. **Download report** saves that same report as `cc-incident-report.json`. Check it before sharing. Keep the original export separately, since the download omits raw details. **Clear** resets the view.

Include any relevant power events or restarts when you report a fault. If you have readings from the access point, include the normal range alongside the readings during the outage. Noise levels can change for ordinary reasons. That change alone can't identify a transmitter or tell you what someone intended.

Report suspected interference to the network owner or your radio regulator. In the US, see the FCC's guidance on willful interference under 47 U.S.C. 333. Don't transmit a test jammer, retaliate, approach suspected equipment or confront anyone.

[AntiHunter report reader](https://github.com/LxveAce/cyber-controller/blob/dev/src/core/incident_import.py) | [Incidents page](https://github.com/LxveAce/cyber-controller/blob/dev/src/ui/web/templates/reform.html)
