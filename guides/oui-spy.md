# OUI-Spy and the Unified Blue build

This guide follows the development version for 2.1. Some controls shown here are missing in 2.0.1.

A vendor name in a report can be a useful clue when you're checking your own equipment. OUI-Spy looks at the first part of a Wi-Fi or Bluetooth address and tries to associate it with an organization. That prefix is the OUI, short for organizationally unique identifier.

Colonel Panic maintains several related projects. If you're trying to match a board to the entry in Cyber Controller, look for **OUI-Spy Unified Blue**. The shorter [OUI-Spy project page](https://github.com/colonelpanichacks/oui-spy) describes the family. The [firmware project](https://github.com/colonelpanichacks/oui-spy-unified-blue) is the one the app points to.

## Is the right board in the box?

Check whether you're buying an assembled detector, a development board or just the printed circuit board. If you expect a light or audible alert, check that the hardware is fitted and that the installed build supports it. A bare development board can look quite different from the finished detector in a photo.

The Cyber Controller profile names the Seeed XIAO ESP32-S3 and the LILYGO T-Display S3 in its description. Its board list gives only **ESP32-S3 Generic** with 8 MB of flash. You won't find a separate pin diagram there for the T-Display. Before wiring anything, compare the exact revision with the firmware project's board notes. Two boards with the same chip can use different pins for the same job.

## Where the installation stops

Open **Device > Firmware** and set the filter to **All categories**. Type **OUI-Spy** with the hyphen. If you search for "Unified Blue" alone, the shorter name on the page can be easy to miss.

The row appears under **Not available from this workspace** with a source-only message. Cyber Controller assigns that message from its profile. You might see a compiled file on the project's own release page and still see this warning in the app. Choosing a port won't make a **Flash** button appear.

If you need an installation, use the Unified Blue project's instructions for the specific board. The project uses PlatformIO. Save your existing settings and a way back to the old firmware before starting. If you're comparing a local build with a download, check whether each is a full image or just the application. A shared `.bin` ending doesn't make them interchangeable.

If PlatformIO opens the port but can't start an upload, check how your board enters download mode. Many ESP32-S3 boards use BOOT held down during a reset. Release BOOT afterward. If the same startup line keeps repeating after a write, check the image type and the board's flash capacity before trying a full erase. An erase will also remove saved settings.

## Check an existing unit over USB

Use a cable you know carries data. Close any upload tool or browser tab that still has the serial port open.

1. In **Device > Dashboard**, click **Scan Ports**. Select the port under **Devices** and click **Connect**.
2. Expand **Serial Terminal** and check the port shown at the top. If the unit prints a startup message, compare the name and version with the firmware you expected.
3. When you're through, return to the board's row and click **Disconnect** before opening another serial monitor.

This profile has no dedicated command list or reader for OUI-Spy reports. The terminal can show text the board sends. Don't assume every vendor it mentions will appear in **Hunt > Targets**.

## Check what the app kept

Under **Hunt > BLE**, click **Refresh reports** and compare **Source** with the connected port. The latest 200 scan reports stay here until the app closes. **Clear scan reports** leaves both **BLE session history** and shared targets intact.

Open **BLE session history** before deciding to save anything. **Memory** holds up to 4,096 reports. **Persistent disk** requires consent because it stores plaintext. It can keep four 16 MiB segments. Use **Save storage choice** and restart for a change to take effect. When full, history refuses new reports. Switching storage doesn't remove old segments.

## A missing alert

If you can read the output but the board stays silent, check the hardware first. Does this particular assembly have a buzzer? Does the build drive that part? If you expected a setup network, consult the instructions for the version actually installed. Cyber Controller doesn't configure that network.

If even the port is missing, try another data cable and a direct USB socket. Check whether your board uses native USB or a bridge such as CP210x or CH340 before installing drivers. For scrambled text, disconnect and compare **Settings > Serial Defaults > Default baud** with the project's serial rate. The profile lists 115200. Choose **Save Settings** and reconnect.

Finally, a missing vendor can be normal. A phone can change its address, and a prefix can identify a component supplier shared by many products. Neither the presence nor the absence of a match tells you who was there. Keep checks to equipment you're authorized to monitor. Don't follow people by their devices. Remove addresses and locations from anything you share.

[Cyber Controller's OUI-Spy profile](https://github.com/LxveAce/cyber-controller/blob/dev/src/config/profiles/oui_spy.json)
