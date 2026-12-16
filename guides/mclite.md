# MCLite on a T-Deck Plus or T-Watch Ultra

This guide follows the development version for 2.1. Some controls shown here are missing in 2.0.1.

MCLite is laserir's fork of MeshCore for a pair of LilyGo handhelds. It lets you send direct messages over LoRa and use encrypted channels away from a phone network. The firmware also supports sharing a GPS position and sending an SOS. Try an ordinary message with someone nearby before you take it out of range of your usual communications.

Cyber Controller has a separate entry for the main MeshCore project. If you're following laserir's instructions, look for **MCLite (MeshCore fork)**. A search for MeshCore alone can turn up both.

## Which one is on your bench?

On a **T-Deck Plus**, look for the physical keyboard and check the full model name. A seller who lists a T-Deck without saying Plus hasn't given you enough information to choose the file. Ask for a photo of the model label. For the watch, check that the model is **T-Watch Ultra**. A filename that says T-Deck won't do even if its version number matches the watch release.

The [MCLite profile](https://github.com/LxveAce/cyber-controller/blob/dev/src/config/profiles/mclite.json) lists an ESP32-S3 with 16 MB of flash and an SX1262 radio for both models. The board needs the right connections to its own display and controls. That's why a chip check can pass for the wrong file.

Check the radio band before buying a device to join an existing group. Compare it with the band's permitted use where you plan to operate. Fit the matching LoRa antenna before powering a unit with an external antenna socket. If the device has a built-in antenna, check the case and antenna for damage before use.

## Save the old setup

If you already use the handheld, keep a private copy of your settings and keys. Copy anything you want to keep from a removable card too. Don't assume that a new image will retain your identity. Keep each device's backup separate, even if everyone shares a channel.

Charge the battery and use a USB cable you know can carry data. If another program uses the USB connection for messages or logs, close that connection before you open the firmware page. In Cyber Controller, select the device under **Device > Dashboard** and click **Disconnect** if it's already connected.

## Install the build for the right screen

1. Connect the handheld. Use **Scan Ports** on the Dashboard if you aren't sure which port appeared. Open **Device > Firmware** and select that port under **Target Port**.
2. Enter **MCLite** in **Search firmware**. Open **No build chosen** on the **MCLite (MeshCore fork)** row to load the release files.
3. Read past the first few letters. A name beginning `mclite-watch-v` belongs to the **T-Watch Ultra**. The shorter `mclite-v` belongs to the **T-Deck Plus**. If the naming changes, check [laserir's release notes](https://github.com/laserir/MCLite/releases) before you choose.
4. Use **Find and compare builds** to check the screen variant. Leave **Profile setting** for this merged image. **App only** can't split it. For a local [backup](firmware.md) with remote access off, tick **Back up this board before flashing**. Click **Flash**. Check the port and firmware again in the overwrite question. If either is wrong, cancel. Once you confirm, keep the cable connected and follow **Flash output** until it gives a final result.

The app expects a single merged `.bin` file. The HTML configuration tool you may see among the release downloads isn't firmware. You won't have to enter an address for the image.

**Capabilities** reports **Profile only**. The Meshtastic inbox under **Device > Mesh** can't read MCLite messages.

## Get a reply before you leave home

Check the version on the device after it starts. On the T-Deck Plus, confirm that the keyboard works. On the watch, make sure the display responds to your input. **Flashed and verified** covers the data written to flash. It can't tell you whether the other end of a conversation can hear you.

Use MCLite itself to check your identity and select a lawful region for your hardware. Follow local limits on power and airtime. With another member of your group, compare radio settings and make sure you're both using the intended channel. Send a short message that contains no private information and ask for a reply. Check who can see a location before sharing a fix. An SOS feature is no guarantee of emergency contact.

Cyber Controller's **Terminal** can show any serial text the handheld emits after you use **Connect** on the Dashboard. This profile has no MCLite command set. A quiet terminal doesn't tell you whether the mesh works.

## When a step goes wrong

**The device charges but there's no port.** Try another data cable and a direct USB socket. Check the operating system's USB list. A native USB connection can reappear under a different port after a restart. Rescan and check the name before selecting it again.

**The board doesn't answer.** Release the port in any companion program. Read **Download mode help** on the Firmware page. Check the model's own button instructions before trying a bootloader sequence. If you've set a high flash speed, use **Settings > Flash Defaults**, choose **115200** and click **Save Settings**.

**The screen looks wrong or the device keeps restarting.** Wait for the write to finish. Check the power supply and the whole filename, especially the word `watch`. If the app warns that a write may have happened, record the final line and inspect the device before trying again. Don't erase the only copy of your settings to diagnose a display problem.

**A setting disappears or a companion won't connect.** Check that the setting survived a normal restart. If your release stores it on a card, check that the card is readable before formatting anything. Release the serial port in Cyber Controller before trying another client. For short range or unusual heat, stop transmitting and check the antenna and band with power off.

[MCLite by laserir](https://github.com/laserir/MCLite) uses the MIT license. It's a fork of [MeshCore](https://github.com/meshcore-dev/MeshCore).
