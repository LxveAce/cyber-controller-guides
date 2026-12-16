# Check a software radio and read its results

The Radio controls on this page are part of the 2.1 development version. You won't find them in 2.0.1.

Use the computer the receiver is plugged into. Use a suitable antenna and a USB connection that carries data. Check local restrictions before listening, recording or sharing. Use signals you're allowed to receive and keep recordings private.

## Find out which program has the receiver

Open **Radio > Receivers** and click **Refresh**. If you have more than one receiver, compare the index and serial number. Check for **Idle** or **In use**. A decoder can keep a receiver busy while you're looking at a different page. Stop the job that owns it and wait for the card to show it's free.

Under **Receiver programs**, check which programs are **Ready** or **Missing**. If the program is installed but the app can't find it, enter the full local path to the trusted executable where offered and click **Save**. Read the version result. **Clear** returns the path to automatic lookup. Watch for a notice that a change lasts only until the app closes.

- On RTL-SDR, use **Check samples**. Read the result and check how many samples were lost. If samples keep dropping, check power and try a direct USB connection before recording.
- On HackRF, **Check receiver** only checks for a response. You can use spectrum sweeps and a waterfall. The app can't tell whether a PortaPack is attached or count it as a second receiver.
- For LoRa, look under **LoRa > Radio** and **Packets**. A LoRa connection won't appear as an RTL-SDR decoder input.

For an idle RTL-SDR, **Measure clock** can give a pending correction in parts per million. Compare **Pending** with **Applied**. Measuring doesn't apply the number. Use **Apply** with the displayed value if appropriate. **Reset to 0 ppm** clears the applied correction.

## Compare a snapshot with live readings

In **Radio > Spectrum**, choose **Receiver** and **Band**. Click **Check spectrum** for a single sweep. Read the frequency scale and **Strongest bins**. A peak shows relative power at a frequency. It doesn't identify the transmitter.

**Start waterfall** adds a row for each sweep, newest first. The view keeps up to 24 sweeps and stops when you leave the tab. An incomplete sweep also stops the display. After you click **Stop waterfall**, a sweep already in progress may need up to eight seconds to finish.

For a room comparison, treat **Local signal heatmap** as a floor plan. Pick a square for the spot where you measured. Each sweep updates that square with its peak. Select it again to pause. Changing receiver or band resets the grid.

## Read your own sensor reports

For a compatible sensor you own, check its documentation for the frequency. The [decoder registry](https://github.com/LxveAce/cyber-controller/blob/dev/src/core/sdr/decoders.py) lists one decoder, `rtl_433`. Check the program and free an RTL-SDR first.

1. Open **Radio > Decoders**. Choose **Receiver** and **Decoder**. Enter **Frequency (Hz)** in hertz. The Listen page uses MHz, a different unit. Leave **Gain (dB)** empty for automatic gain.
2. Click **Start decoder**. In **Decoder jobs**, check the receiver and state. Open **Records** for the job you just started.
3. Compare the time and model with the device you expected. Read **Dropped** alongside the record count. An empty list can mean the job failed, the format wasn't recognized or no reading arrived.
4. Use **Stop** on that job when finished. **CSV** and **JSONL** export records. Check the exported fields for private identifiers. **Delete** on a finished job can remove its saved records too.

## Listen and save audio

Read **Receive only** under **Radio > Listen** before **I understand · Listen**. Use a permitted preset or enter a frequency in **MHz** and choose **Tune**. Check the mode. Start with low volume and press **Play**. If the level changes but you hear nothing, check volume and squelch. If there's no stream, check for a busy RTL-SDR and browser audio support.

**Record** becomes available after audio starts arriving. Click **Stop recording** and wait for the recording to finish. **Stop** ends listening. Under **Local recordings**, click **Refresh** and check duration and size. **Play WAV** lets you check a finished file. Stop playback before removing a file.

## Read aircraft data and keep a capture

Under **Radio > Aircraft**, check **Aircraft source** before **Start viewer**. Pick a configured local source or an available reader. If a Drive session already supplies the feed, use **Join drive**. Check the source in the status line.

Select a row and compare **Last heard** with **Position age**. New messages can arrive without new coordinates. **Show route** leaves gaps where reception broke. When there's no receiver fix, the view centers on the track.

**Start capture** and **Finish capture** mark the part you want to keep. Closing the viewer finishes an active capture. Open **Captures** for the local files. Look for **Track CSV**, **Frames AVR** or **GeoJSON** according to the data saved. Drive exports are separate. Removing a group here removes all its local files.

[Receiver controls](https://github.com/LxveAce/cyber-controller/blob/dev/src/ui/web/static/sdr_panel.js)
