# Chasing Your Tail NG

This guide follows the development version for 2.1. Some controls shown here are missing in 2.0.1.

If you've brought an ESP32 for this one, leave it unplugged. ArgeliusLabs built Chasing Your Tail NG as a Python program for Linux, including Raspberry Pi. It analyzes observations from Kismet to look for devices that keep turning up over time.

That distinction matters if you're about to buy a board. A Raspberry Pi can run the Linux software. The spare ESP32 in your drawer can't run the same download.

## Why there's a board in the list

Open **Device > Firmware**. Set the category to **All categories** and enter **Chasing Your Tail NG** in **Search firmware**. Search by the long name if you've been looking for CYT-NG. The search checks the name you see on the page.

The result appears under **Not available from this workspace**. It says "The project publishes source code only, so there is no firmware file to flash." You'll see the reason in the space where other rows have a build list and a **Flash** button.

The [Cyber Controller profile](https://github.com/LxveAce/cyber-controller/blob/dev/src/config/profiles/cyt_ng.json) includes an ESP32 Generic board entry. Its notes explain the catch. The Python project doesn't supply an ESP32 image. A port listed in **Device > Dashboard** means the computer can see a serial device. It doesn't change which software that device can run.

You can stop troubleshooting USB here. Holding BOOT, switching the serial speed or trying a second cable won't turn a source archive into firmware. Don't erase what's on the board.

## Read the built-in report

Open **Hunt > Tail Detect** to review observations already in Cyber Controller. This view uses the project's method. You don't need the Linux program to read it.

**Minimum persistence** measures how many of four five-minute windows contain an observation for an address. The current window counts. At **0.50**, two windows are enough. Ten reports in the same window still count as one. The app uses Bluetooth LE and Wi-Fi client observations with addresses. An unavailable report says nothing about how many devices met the threshold.

Use **Ignore** for a personal device you recognize. Check **Ignored personal devices** and choose **Restore** beside the device to include it again. These choices and the threshold apply only in this tab. A high score doesn't establish that someone followed you.

## If you're setting up the Linux program

Start with the [project maintained by ArgeliusLabs](https://github.com/ArgeliusLabs/Chasing-Your-Tail-NG). Use the installation notes for the copy you've downloaded. If you have a Pi, check the operating system and Python requirements before buying accessories. You need somewhere private to keep the observations and any reports you generate.

If you already have an authorized Kismet log, start there. Keep the original and work from a copy. Record the time covered by the log and any gaps you know about. A report made from part of a day can look very different from one made from the whole day.

There's no first boot to watch in Cyber Controller. Check the program's own output on Linux to see whether it opened the intended data. A report with no repeated sightings and a run that read no records need different fixes.

## An empty report

Start by checking the file. Is it the one from the session you meant to review? Can the account running the analyzer read it? A copied shortcut or a path that still points to the original computer is easy to miss.

If the file opens, check the period the observations actually cover. A log can include a long break while a laptop was asleep. Two observations just either side of a gap tell you very little about what happened in between. If you combine reports, check the clocks and time zones before deciding that events overlap.

## What a repeat sighting means

Imagine seeing the same label on the train on two mornings. You might share a commute with somebody. You might also have carried the same headphones both days. A common name can belong to several devices, and a device can change its address. A repeated label alone tells you nothing about intent.

Use only data you're authorized to collect and review. Network names and precise times can reveal a routine even after you've removed device addresses. Keep those details out of public support requests. If you're concerned about your safety, preserve the original privately and ask someone you trust for help.

ArgeliusLabs publishes Chasing Your Tail NG under the MIT license. [Kismet](https://www.kismetwireless.net/) is a separate project.
