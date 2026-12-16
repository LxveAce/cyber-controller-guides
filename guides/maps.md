# Put a survey and a GPS trail on the same map

The local preview layers and tile review described here are in development for 2.1. Version 2.0.1 lacks both.

Open **Map > Layers**. If you're looking at a recent trip, choose the **Session** first. **All sessions** can put two trips through the same neighborhood on top of each other.

## Check the position source

Choose **Connected board**, **Drive GPS** or **Off** under **Map GPS source**. Check the source and the age in seconds. If the app calls a fix uncertain, read the reason before using **Center on GPS**. A marker can represent an old reading. Switching sources can't fill gaps in an existing GPS log.

Use **Layer** to look at one kind of observation. Check the name and count in the table beside the position. **Fit** brings the data back into view after zooming. **Refresh** checks the session again.

## Save a route you can recognize later

1. Open **Drive > Files > Drive trails**. Click **List sessions and saved trails**.
2. Pick a **Drive session** and click **Load map snapshot**. Check for a sampling notice. A snapshot may contain only some of the positions in the original trip.
3. Expand **View coordinates** and check the latitude and longitude. A session without a GPS track can't supply a trail.
4. Enter a **Trail name** of up to 80 characters. Use **Save trail**. If the name already exists, check the replacement question before answering. **Open trail** reads a saved copy.

Trails stay on this computer and hold up to 5,000 points each. The app won't read a trail file larger than 1 MiB. Avoid putting a home address in the name.

## Compare the track with a local file

In **Map > Layers**, use **Preview on the offline map**. Enter the full local path to a WiGLE CSV exported by the app, an ESP32-DIV CSV, Kismet NetXML or a closed Kismet database. Click **Plot survey**. For a missing point, check rejected rows under [Drive > Files](surveys.md).

Use **List saved trails**, pick the saved route and click **Plot trail**. If you already have the right trail open in Drive, choose **Use trail loaded in Drive**. Switch **Preview layer** between **Survey only** and **Trail only**. Then choose **All local layers** to compare them together. This preview doesn't save or upload your log. Choose **Clear preview and return to sessions** when finished.

## Check the street map before going offline

**Map > Offline maps > Coarse overview** uses bundled Natural Earth borders and coastlines. You won't see streets there. Try **Show area** for a smaller region or **World** to reset the view.

For street detail, switch to **Cached tiles**. Choose a **Provider** and enter the **Area** in south, west, north, east order. For example, `40.70,-74.03,40.75,-73.97` describes a small rectangle. Keep west longitudes negative in this example.

1. Click **Show**. It reads the local cache. Check the number missing. Blank squares indicate gaps. If no tiles load, the coarse overview can appear instead. **Stop reading** interrupts the cache read.
2. To fill gaps, work at the computer running the app. Click **Save source and review**. This saves the provider choice. Check the attribution, area, zoom and disk estimate. A request covers at most 64 tiles of up to 1 MiB each.
3. Downloading reveals your IP address and the area to the provider. Only proceed if you're comfortable sharing both. The download button gives the number of tiles and says **once**. Check the saved and failed counts afterward. Use **Show** again before relying on the cache.

Changing the provider or bounds invalidates the review. If it expires, start with **Show**. A failed read differs from an empty cache. Retry the read before requesting another download.

## Keep camera records separate

**Map > Flock / ALPR** can request community camera records from OpenStreetMap through Overpass. **Load cameras** uses an area. Community entries can't confirm a detection by your board.

Use **Local GPS log and heatmap** for timestamped observations from a [Flock log](flock-you.md). For a camera file, use **Local camera files > Review GeoJSON** instead. Check rejected features and attribution. **Save all rows as CSV** includes locations and identifiers from every page. Keep the attribution with the local export. Check the file before sharing it.

[Map controls](https://github.com/LxveAce/cyber-controller/blob/dev/src/ui/web/static/geo_map.js) | [Offline maps](https://github.com/LxveAce/cyber-controller/blob/dev/src/ui/web/templates/views/map-offline.html)
