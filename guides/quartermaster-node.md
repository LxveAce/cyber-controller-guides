# Connect a Quartermaster scanner board

Scanner Nodes is in development for 2.1. You won't find it in 2.0.1.

Valley Tech Solutions' Quartermaster Node reports Wi-Fi and Bluetooth LE observations over USB serial. You can start with one wired board. You don't need a hub or a record under **Device > Mesh > Provisioned Nodes**.

Use only equipment and networks you have permission to survey. The app warns, "An active scan sends probe requests." Hub boards also talk to each other by radio. Keep survey files private.

## Check what you have

The profile lists Seeed XIAO boards with an ESP32-C5, C3, C6 or S3. For Espressif boards it lists the C3-DevKitM-1 and the C5, C6 and S3 DevKitC-1 models. Check the full part number. The C5 DevKitC-1 entry requires chip revision 1.0 or later. The images specify 4 MB of flash. Check the board's antenna requirements before powering it.

If the board already runs Quartermaster, skip the write. Connect it with a USB data cable and go to **Scanner Nodes > Boards**. If there's no port, try a direct USB connection and check the operating system's device list. A charge cable can light the board without giving you a port.

## If the board needs firmware

Open **Scanner Nodes > Firmware**. Compare your chip and filename under **Scanner firmware**. The profile uses version 1.3.0 from a fixed upstream revision. **Verify local firmware** lets you enter a **Folder** and **Check folder**. Read the result for the files there. Checking a folder doesn't select those files for installation.

A first install writes the whole image and clears the light, country and hub settings. Record those first. A hub can lose its wireless members. This profile doesn't offer an update that keeps those settings.

1. Close an idle scanner link before using its port. Click **Open flash list** to open **Device > Firmware**.
2. Select **Target Port** and search for **Quartermaster Node**. Open **Find and compare builds** and choose the first install for the exact chip. Leave **Profile setting** selected.
3. Review the [backup options](firmware.md) before **Flash**. Check the port in the overwrite question. The app checks the image against its pinned SHA-256. If the digest differs, stop.
4. Follow **Flash output** to the end. Once the job finishes, check the port again. A USB board may come back under a different name.

## Read the first report

Under **Scanner Nodes > Boards**, click **Open** beside the board's port. **In use** means you need to find which session holds it. Wait for active work to finish before closing a connection.

Find the ID under **Found boards**. Check **Recent board activity** and the reported firmware on **Firmware**. Give the board a short **Name** and click **Save**. Look for it under **Saved boards**. A saved name can outlast a connection. Check the link state and watch the sweep count. Rising dropped or lost counts mean you may be missing reports.

## Check a survey plan

On **Plan**, check **Country** against your actual location. Review the band choices and **Bluetooth LE** before **Preview**. Check which saved boards have assignments. If there are none, return to **Boards** and check the live links. Preview again after changing a setting.

For an authorized survey, **Start run** sends the plan. Read **Board responses** for each board. A running session alone doesn't tell you that every board accepted its part. Use **Stop run** here for a standalone run. If the status says **Running in Drive**, stop the recording in **Drive**. Check the board states afterward.

## When several boards share a hub

Open **Hub** with your wired board connected. **Make hub** selects the wired board for the role. Wait for **Active hub**. A remembered hub can be offline.

**Pair for 60 seconds** opens a window for requests. Check each pending ID against your own hardware before **Admit**. Use **Close pairing** when finished. **Check board** asks an admitted member for a reply. A membership entry alone can't establish current contact.

A "foreign" label or an imported log doesn't show a live partner link. This view doesn't support live records from third-party hubs or 6 GHz bridge status.

[Quartermaster by valleytechsolutions](https://github.com/valleytechsolutions/Quartermaster) uses GPL-3.0-only. See the [profile and image hashes](https://github.com/LxveAce/cyber-controller/blob/dev/src/config/profiles/quartermaster_node.json).
