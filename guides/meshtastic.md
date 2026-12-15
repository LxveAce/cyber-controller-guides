# Meshtastic on a Heltec LoRa board

Meshtastic turns a LoRa board into a node for exchanging messages without a cellular connection. The Meshtastic project publishes the firmware and clients. Use Cyber Controller to install the board image, then use a [Meshtastic client](https://meshtastic.org/docs/software/) to check the node and set up your channels.

## Identify the Heltec before you plug it in

Look for the revision printed on the board. If you're buying one, ask the seller which revision you'll receive. An order page that covers several variants can show the same photo for each.

- The **Heltec LoRa V3** entry lists an ESP32-S3 with **8 MB** of flash. Look for `heltec-v3` in the build name.
- The **Heltec LoRa V4** entry also lists an ESP32-S3, this time with **16 MB**. Its build name contains `heltec-v4`.

Both entries in the [Meshtastic profile](https://github.com/LxveAce/cyber-controller/blob/dev/src/config/profiles/meshtastic.json) describe 915 MHz hardware. That's a detail about the listed boards. Check the band marked on yours and the rules where you intend to use it before buying an antenna or choosing a region.

**Attach the matching LoRa antenna before connecting a battery or USB power.** A radio that transmits without a suitable antenna can suffer damage. Check any adapter or short antenna lead as well. If you add a battery, check the connector polarity against the board documentation. A GPS receiver is optional for a messaging test.

If you're updating an existing node, export your configuration with your usual client where possible. Keep a private copy of your channel keys. A screenshot of a channel link or QR code can give someone else access, so keep those out of support reports.

## How to find the right image

1. Close the client's USB connection and any browser tab using the serial port. Attach a data cable. On **Device > Dashboard**, click **Scan Ports** and find the port that appeared. If Cyber Controller has it open, select it and click **Disconnect**.
2. Go to **Device > Firmware**. Choose that port under **Target Port** and search for **Meshtastic**.
3. Open **No build chosen**. Find the build for your exact revision. The release contains a ZIP archive for the chip family. Cyber Controller looks inside for the board's factory image ending in `.factory.bin`.
4. Check the build again before you click **Flash**. The overwrite question shows the firmware and port. If they match, confirm and keep the board connected while you watch **Flash output**.

If you see **Choose the build for your board, then press Flash**, the app has narrowed the choices to the chip that answered. You still need to distinguish V3 from V4. If your revision is missing, stop and compare the files with the [Meshtastic release](https://github.com/meshtastic/firmware/releases). Don't pick a similarly named build to get past the question.

Some Meshtastic boards use a different installer. For example, the profile lists the T-Echo and RAK4631 under UF2. The workspace doesn't offer a UF2 write. An ESP32 image won't work on those boards.

## Check the node

Let the board start after the final message. **Flashed and verified** means the writer checked every region it wrote. **Flashed** alone gives you less evidence. In either case, read the version in the Meshtastic client and check that the screen works. Leave Cyber Controller disconnected if your client needs the same USB port.

Before transmitting, check the [LoRa region and modem preset](https://meshtastic.org/docs/configuration/radio/lora/) in your client. Pick the region where you actually are and observe the local power and airtime limits. Compare the preset with another node you control. Check the channel settings privately and exchange an ordinary test message. A reply from the other person is a better check than seeing your own message on screen.

## If you get stuck

**No port.** A lit display can mean the cable carries power only. Try a known data cable at a direct USB socket. If the operating system shows a USB bridge with a driver warning, check the marking before choosing a CP210x or CH34x driver. On Linux, check serial permissions if the port exists but won't open.

**No answer during flashing.** Close other programs using the port. For boards with BOOT and RESET, follow **Download mode help**. Hold BOOT, tap RESET once and release BOOT when the board connects. If you previously raised **Flash baud** in **Settings**, try **115200** and click **Save Settings**.

**Blank display or repeated resets.** Check the power and compare the printed revision with the selected filename. A matching ESP32-S3 chip doesn't prove the image drives your display correctly. If verification failed or a write may have happened, save the last error and check what boots before retrying.

**The node starts but nobody hears it.** Check the region first. Compare the channel and modem preset at both ends. For unexpectedly short range, power down before inspecting the antenna connection. Rewriting a working node can lose the settings you need to compare.

[Meshtastic firmware](https://github.com/meshtastic/firmware) uses GPL-3.0.
