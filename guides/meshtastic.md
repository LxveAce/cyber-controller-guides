# Meshtastic on a Heltec LoRa board

The Mesh status and message controls are in development for 2.1. They aren't in 2.0.1.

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
4. Use **Profile setting** for the merged factory image. **App only** can't split it. For an ESP backup on this computer with remote access off, tick **Back up this board before flashing**. Check the build again before you click **Flash**. The overwrite question shows the firmware and port. If they match, confirm and keep the board connected while you watch **Flash output**.

If you see **Choose the build for your board, then press Flash**, the app has narrowed the choices to the chip that answered. You still need to distinguish V3 from V4. If your revision is missing, stop and compare the files with the [Meshtastic release](https://github.com/meshtastic/firmware/releases). Don't pick a similarly named build to get past the question.

Some Meshtastic boards use a different installer. For example, the profile lists the T-Echo and RAK4631 under UF2. The profile also lists RP2040 and RP2350 builds. On the computer with the bootloader drive attached, **UF2 bootloader drive > Find UF2 drives** lists identified drives under **Target drive**. A listed drive doesn't mean the selected profile can write it. If the app refuses the build, use the project's installer for that exact board. Even a completed file copy leaves board acceptance unknown. An ESP32 image won't work on those boards.

## Check the node

Let the board start after the final message. **Flashed and verified** means the writer checked every region it wrote. **Flashed** alone gives you less evidence. In either case, read the version in the Meshtastic client and check that the screen works. Leave Cyber Controller disconnected if your client needs the same USB port.

Before transmitting, check the [LoRa region and modem preset](https://meshtastic.org/docs/configuration/radio/lora/) in your client. Pick the region where you actually are and observe the local power and airtime limits. Compare the preset with another node you control. Check the channel settings privately and exchange an ordinary test message. A reply from the other person is a better check than seeing your own message on screen.

## See who heard the node

Close the client if it holds the port. Connect the board under **Device > Dashboard**, then open **Device > Mesh**. Use **Refresh** and choose your node if asked. Check **Hardware** and **Port** against the board in front of you. If part of the report is missing, reconnect once the port is idle. Meshtastic uses a binary protocol. Choosing a text firmware by hand won't supply a Meshtastic report.

Read the region and modem preset here. Keep your Meshtastic client for changing them. **Last heard** for your own node uses the app's clock at refresh. Under **Active channels and mesh peers**, peer times use the node's clock. Signal-to-noise ratio describes the last hop. An arrow in **Mesh topology** points toward the node that heard the other one directly. It doesn't guarantee a path back.

## Check the inbox

Under **Meshtastic messages**, leave **Inbox port** blank to find connected nodes or enter a known port. Click **Read messages**. Check the port above the newest message.

Choose **Channel** and check **Destination** before typing. Everyone on the channel may receive a channel message. **Send message** accepts up to 233 UTF-8 bytes, so a message can reach the limit in fewer than 233 characters. The node can accept your message without the other person receiving it. Click **Read messages** again to look for a reply.

The app holds the latest 1,000 messages per port in memory until it closes. Check the dropped count for gaps. **Remove** and **Clear local list** affect only this local history. **Provisioned Nodes** on the same page belongs to a different system.

## If you get stuck

**No port.** A lit display can mean the cable carries power only. Try a known data cable at a direct USB socket. If the operating system shows a USB bridge with a driver warning, check the marking before choosing a CP210x or CH34x driver. On Linux, check serial permissions if the port exists but won't open.

**No answer during flashing.** Close other programs using the port. For boards with BOOT and RESET, follow **Download mode help**. Hold BOOT, tap RESET once and release BOOT when the board connects. If you previously raised **Flash baud** in **Settings**, try **115200** and click **Save Settings**.

**Blank display or repeated resets.** Check the power and compare the printed revision with the selected filename. A matching ESP32-S3 chip doesn't prove the image drives your display correctly. If verification failed or a write may have happened, save the last error and check what boots before retrying.

**The node starts but nobody hears it.** Check the region first. Compare the channel and modem preset at both ends. For unexpectedly short range, power down before inspecting the antenna connection. Rewriting a working node can lose the settings you need to compare.

[Meshtastic firmware](https://github.com/meshtastic/firmware) uses GPL-3.0.
