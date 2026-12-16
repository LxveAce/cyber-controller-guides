# Sky-Spy and drone Remote ID

This guide follows the development version for 2.1. Some controls shown here are missing in 2.0.1.

Sky-Spy is Colonel Panic's receiver for drone Remote ID broadcasts. A report can contain an aircraft identifier and location information. An aircraft ADS-B receiver listens for a different kind of broadcast. If you're looking at a list of crewed flights, that list won't tell you whether Sky-Spy is working.

Keep reception passive and lawful. Check whether you're allowed to record and retain the information before saving it. Don't publish operator locations, approach an operator or interfere with a flight.

## Read the last two characters on the module

A listing that says "XIAO" or "ESP32" leaves out the detail that matters here. Look for the chip family on the board or the full part number on its packaging. The [Sky-Spy profile](https://github.com/LxveAce/cyber-controller/blob/dev/src/config/profiles/sky_spy.json) describes these options.

- **ESP32-S3 Generic** has 8 MB of flash in the profile. If a listing quotes 8 MB of PSRAM, check the flash figure separately.
- **ESP32-C5 Generic** includes the Seeed XIAO ESP32-C5. The profile lists 4 MB of flash for this board.

If yours says **C6**, stop before using a C5 image. A similar board outline and the same flash capacity don't make the processors interchangeable.

Check what comes with the board. If the manufacturer's design calls for a separate antenna, make sure the correct one is present and connected as its instructions show. If you expect a buzzer, confirm your particular assembly includes one. The generic board names don't specify an alert circuit.

## Find Sky-Spy in Cyber Controller

Open **Device > Firmware**. Set **All categories** and type **Sky-Spy** into **Search firmware**. The matching group opens as you type. You can do this before you buy a board.

Look under **Not available from this workspace**. The message says the project publishes source code only. The app uses that classification for Sky-Spy without looking up a new release on each search. There's no build to pick or **Flash** button on this row. Changing the flash speed won't affect it.

For a blank board, check [Colonel Panic's Sky-Spy project](https://github.com/colonelpanichacks/Sky-Spy) for the build and installation instructions for your exact revision. Check that the project lists your board before committing to a purchase. A generic entry in Cyber Controller can't guarantee that a download exists today. Before replacing working firmware, save the settings you need and keep the software that will let you restore it.

If an external uploader can't connect, make sure no other program has the port open. Check the manufacturer's download-mode instructions. On boards with BOOT and RESET, a common sequence is to hold BOOT, tap RESET and release BOOT. If verification fails during a write, the board may already have changed. Keep the uploader's last few messages and check the image and cable before trying again.

## First check after installation

Close the uploader and its serial monitor. Use a USB data cable to attach the receiver directly to the computer.

1. Open **Device > Dashboard** and click **Scan Ports**. Select the receiver under **Devices** and click **Connect**.
2. Expand **Serial Terminal**. Match the port beside its heading to the receiver. With several devices connected, you can also open **Terminal** and select the individual port.
3. Check for a readable startup message or status text from the board. A connection message from Cyber Controller only tells you about the serial link. Compare anything the board prints with the documentation for the installed version.

**Offline Data** offers **Drone Remote ID** under **Decoder**. It expects drone-mesh-mapper output. The workspace has no dedicated Sky-Spy report decoder. If the board prints structured text, you can read that text in the terminal. You shouldn't expect the app to turn those lines into markers on a flight map.

## No sound, no text or no reports?

**No sound, readable text.** Check the board description before assuming the receiver failed. A build for a different revision may use different alert hardware. A particular number of beeps isn't a reliable test across builds.

**No port or no text.** Try a known data cable. If the board has a USB bridge, check its driver. On Linux, check that your account has permission to open the port. A second monitor can also keep the port busy. If the board restarted during setup, use **Scan Ports** again and check the port name.

**Scrambled output.** Click **Disconnect**, then open **Settings > Serial Defaults**. Match **Default baud** to the firmware. The profile lists 115200. Click **Save Settings** and reconnect.

**Readable output, no reports.** A quiet log doesn't rule out a drone overhead. Reception depends on what was broadcast and what the receiver could hear. Signal strength alone doesn't establish distance or direction. Keep identifying details private if you need to ask for help.

Colonel Panic maintains Sky-Spy. The Apache-2.0 credit applies to OpenDroneID.
