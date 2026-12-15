# Check a local ESP32 .bin before you write

A project may give you a single download for a new board and a much smaller one for updating a board that already works. Both files can have the same extension. Before you change anything, find out which one you have. You can do that part with the board unplugged.

## Where the Custom entry leads

Open **Device > Firmware**. Leave **All categories** selected and type **Custom** in **Search firmware**. Under **Not available from this workspace**, the **Custom / local .bin** row explains that the file has to come from your computer.

That's as far as this page goes with a local file. The profile names Espressif's esptool, but there's no **Browse** button, profile import or place to type a flash address. You haven't missed a step in Settings. A port selection won't make a file picker appear.

If you want an upstream release and the project has its own available row, clear the search and follow that project's guide. Check its build against your hardware before you accept a write. That path gets the project's release. It won't use a file you happened to save in Downloads.

If you need your particular build, use the publisher's documented local install method or the build system that produced it. The rest of this guide helps you check what that method needs and read the board in Cyber Controller afterwards.

## Keep the file with its instructions

Save the release page, exact filename and published checksum together. Check whether the checksum covers the archive or the extracted file before comparing. A digest of a ZIP won't match a digest of the firmware inside. On Windows, PowerShell's `Get-FileHash` uses SHA-256 by default. On Linux, `sha256sum` reads the file without opening a serial port.

If a checksum differs, leave the board alone. Make sure you chose the right file and version. Get a fresh copy from the original publisher if necessary. A matching digest verifies the copy against that reference. You still need to trust whoever supplied the reference.

For a build from your own computer, keep the build log and the rest of its output directory. It's tempting to copy just the biggest file to the desktop. You may be leaving the partition layout and boot files behind.

- **ESP-IDF** builds commonly include a flash argument file in the build directory. Look for the list of files and their addresses, including the bootloader and partition table.
- With **PlatformIO**, check the environment name under `.pio/build/`. Two environments can each produce a file called `firmware.bin`. Keep the environment name with your copy.
- For **Arduino**, check the selected board and partition scheme. Look through the exported binaries and the verbose build or upload log for the role of each file. The sketch binary alone may only contain the application.
- For a web installer, look at the publisher's manifest if available. Match the chip family first, then inspect the parts and their offsets. A browser download of one part isn't necessarily a copy of the whole install.

For a build artifact from a development branch, record the source revision. Don't mix it with the boot files from a different release just because the filenames match.

## Is it a complete image?

A **merged image** can contain a bootloader, partition table and application at the positions the board expects. A release may call this a factory or full image. Check what the project means by those words. A package described as an update or OTA image often assumes a working installation with a specific partition layout.

With a **multi-file install**, the address belongs to the part. The bootloader starts the application, the partition table describes where things live, and some builds include separate data for a filesystem or startup slot. The biggest file is often just the application.

### An example of reading a layout

Suppose the publisher's instructions for a classic ESP32 list a bootloader at `0x1000`, a table at `0x8000` and an application at `0x10000`. You're holding only the application. A fresh board would still need the other parts. Renaming the file to `factory.bin` wouldn't put them there.

On a different project you might see a single merged file starting at `0x0`. The bootloader inside it can still start farther into that file. Don't add a second offset to an image that already includes the spacing.

The [app's chip rules](https://github.com/LxveAce/cyber-controller/blob/dev/src/core/flash_core.py) show why layouts don't transfer between boards. Common separate bootloader positions include `0x1000` for the classic ESP32 and S2, `0x0` for S3 and C3, and `0x2000` for C5. Some layouts also include `boot_app0` at `0xe000`. These are clues for reading a manifest. The project's build output decides which parts belong together. If the release doesn't explain the layout, ask for it before risking the board.

## Match the hardware

Write down the exact module code, board revision and installed flash capacity. PSRAM doesn't count toward flash. On a handheld, compare the display controller, keyboard and any revision suffix with the build notes. A Cardputer and Cardputer ADV may both report an ESP32-S3 while requiring different builds. On a yellow touchscreen board, even the number of USB connectors can distinguish builds.

If you're shopping for a board to run a particular image, check that the project publishes a full install for that revision. An update file is little use on a blank board. Check whether you need an external USB-to-serial adapter and what logic voltage it uses. A USB socket may supply power without carrying data.

Before replacing the install, export settings using the current firmware's instructions. Take a separate copy of a removable card. Keep keys and private configuration out of shared logs. A full erase can clear persistent settings and the partition table. Make sure you have a way back before agreeing to one.

## Read the first boot

After the publisher's installer finishes, close its serial monitor. Open **Device > Dashboard**, click **Scan Ports**, select the port under **Devices** and click **Connect**. Expand **Serial Terminal**. A native USB board can return with a different port after a reset.

Compare the reported product and version with the file you intended to install. If the project has a screen, check that the display and buttons work. If a board normally prints only at startup, consult its documentation for a normal restart after the installer has finished. A quiet terminal alone can't tell you that the write failed.

Cyber Controller has no generic command set for a file named `.bin`. The firmware running on the board determines the language it speaks. **Connected. Not identified yet.** means the port opened. Don't choose commands for another firmware just to see whether the board responds.

## Work back from the symptom

**No serial port.** Compare the computer's device list before and after plugging in the idle board. Try a known data cable and the programming socket. Match a CP210x bridge to the Silicon Labs driver or a CH340 to WCH. On Linux, check membership in the group that owns the port, often `dialout`. A visible but busy port usually calls for closing another idle monitor.

**Wrong boot mode.** Check the manufacturer's boot sequence. On common ESP32 boards, you hold BOOT while tapping EN or RESET to enter the loader, then release BOOT once the tool connects. Don't assume a handheld uses those buttons. A slower transfer rate can help a marginal link but won't fix the wrong image.

**The tool rejects an option.** Capture the tool version and the full error. The dev checkout specifies `esptool>=4.7,<6`. A separate build environment may run a different copy. Check the project's supported version before changing the toolchain.

**The write finished but the board keeps restarting.** Save the earliest boot lines. An invalid header can mean the bootloader looked where there was no valid image. Check the chip family, flash capacity and whether you used an update on a blank board. An erase alone won't add a missing bootloader. Follow the manufacturer's recovery procedure with a known complete image if you need to restore the board.

**Verification failed.** Don't assume the previous firmware survived. Let the tool finish, then check what the board reports. Replace a suspect cable or unstable power source before attempting recovery. Repeated failures at the same address warrant investigation before more writes.

**Unreadable text.** Match the firmware's monitor speed under **Settings > Serial Defaults**. Save the setting and reconnect the idle board. Many builds use 115200, but the transfer speed in a flash log doesn't tell you the monitor speed.

Use only trusted firmware on equipment and networks you have permission to test. **Evil Portal** can collect private input. Never use real credentials in a demonstration. The earlier M5 examples credited RedneckNetrunner and 7h30th3r0n3's Evil-M5Project. Consult the license supplied with the actual file before sharing a copy.

[esptool by Espressif](https://github.com/espressif/esptool) | [custom.json](https://github.com/LxveAce/cyber-controller/blob/dev/src/config/profiles/custom.json)
