# Check RayHunter on an Orbic RC400L

This guide follows the development version for 2.1. Some controls shown here are missing in 2.0.1.

The Electronic Frontier Foundation's RayHunter looks for unusual cellular signaling that could indicate a cell-site simulator, sometimes called an IMSI catcher. It runs on the hotspot itself. Cyber Controller checks for the service over the network and can install it on an Orbic RC400L.

If you're buying a used hotspot, check the model number on the unit. The card in Cyber Controller is for the RC400L. Similar cases and carrier logos don't establish compatibility. Make sure you can administer the hotspot and that it works on the local network before you change anything. Check your carrier and warranty terms, and use only equipment you're authorized to modify.

## Start with the hotspot

Charge the battery or connect a reliable power supply. Have the admin password for your own Orbic available. If the device already holds settings or records you need, save a private copy before making changes.

The app calls for a **deactivated SIM** for capture. You can check whether the service is installed without establishing that the radio is collecting anything. That's useful when you're looking at a unit someone else set up.

Connect the computer running Cyber Controller to the Orbic's network. The installer talks to the hotspot over that connection. You don't need a serial port or an Android USB driver for this page.

## Find out what's already running

Open **Device > Dashboard** and expand **Orbic / rayhunter**. If you found **RayHunter** under **Device > Firmware**, its row directs you here. Opening the card contacts `192.168.1.1`. If you return to a card that says **Not checked yet**, click **Check status**.

Before entering a password, make sure that address belongs to your Orbic. A home router can use the very same address. If you see a warning about another network sharing the subnet, stop. Check your connections and disconnect the competing adapter if it's safe to do so. Click **Check again** once you're on the right network. The check can miss a conflict, so take an unfamiliar login page seriously even without a warning.

Read the status at the top of the card.

- **running** means the service returned a response the app could read. The card shows a version when available. Choose **open dashboard** to see RayHunter on the hotspot. If it's already running, skip the install.
- **reachable** means something answered at the service address. Cyber Controller couldn't establish that RayHunter was running. Check that you're still connected to the Orbic and allow it to finish starting up.
- **rayhunter status unavailable** means the page couldn't get a status result. Try the check again after confirming that Cyber Controller can reach the hotspot. This message alone doesn't tell you whether RayHunter is installed.

## Install only if you need to

1. Read the **Installer** line. **ready** means Cyber Controller found the installer on your computer. **downloads on first use** means the computer needs internet access to fetch it. A local connection to a hotspot with a deactivated SIM may give you no internet connection at all.
2. Enter your hotspot's admin password in **Orbic admin / WiFi password**. If you've changed the admin password, use the one that works for administration. Don't include it in screenshots or support notes.
3. Click **Install rayhunter**. Read the confirmation. **Installing the service modifies the hotspot and reboots it.** Wait until you can spare the connection before you agree.
4. While the card says **Installing**, keep power connected. A reboot can interrupt Wi-Fi. When the Orbic is back, check which network the computer joined. Reconnect to the Orbic if necessary.
5. Read the installer result, then click **Check again**. Look for **running** and try **open dashboard**. RayHunter works in the background. Don't wait for a message on the Orbic's own screen.

## Check a recording

When the card says **running**, click **Live view**. Check the transport and recording state. **not recording** and **recording state unknown** are different results. In the second case the app couldn't tell. Battery information appears only when available.

A named recording offers **Report** and **Export HTML**. Read the warning counts by level alongside the informational and skipped counts. If you see **incomplete**, keep the coverage note with your findings. Even a complete report can't confirm a cell-site simulator. A missing report is no evidence of a quiet recording.

**Export HTML** saves `rayhunter-report.html`. Check the contents privately before sharing any excerpt.

## If the install stops

**Could not get the rayhunter installer.** Read the rest of the message. If the download failed, check the computer's internet connection. If the release has no installer for your operating system and processor, changing the hotspot settings won't help. If the checksum is missing or doesn't match, stop. Don't substitute an unchecked copy.

**Install failed.** Save the return code and the last useful line from the card. If the installer couldn't log in, check the admin connection to your own hotspot before trying another password. If the installer timed out or the computer lost contact, check the service again after reconnecting. It may have changed the unit before the interruption.

**The dashboard won't open.** Check the network again, especially if your computer switched back to home Wi-Fi during the reboot. The service uses port 8080 on the Orbic. An admin page that loads successfully only confirms access to that page. Refresh the card to check RayHunter separately.

**It's running but there are no alerts.** Check the SIM requirement and whether the hotspot is recording before drawing conclusions. Silence doesn't establish that the area is clear. An alert can also have an innocent explanation. Treat it as a lead and keep cellular records private.

RayHunter by the Electronic Frontier Foundation uses GPL-3.0.

[EFF RayHunter](https://github.com/EFForg/rayhunter) | [rayhunter.json](https://github.com/LxveAce/cyber-controller/blob/dev/src/config/profiles/rayhunter.json)
