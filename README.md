# Roam Beijing · 漫游北京

**[Play in English](https://zhiyaowen999.github.io/roam-beijing/?lang=en)** · **[中文试玩](https://zhiyaowen999.github.io/roam-beijing/?lang=zh)**

[![Play Roam Beijing. A gameplay preview of six stops, from Kunming Lake at sunset to Simatai after dark.](roam-beijing.gif)](https://zhiyaowen999.github.io/roam-beijing/)

What does Beijing look like from a rowboat at sunset?

Start on Kunming Lake and steer through the ninth arch of the Seventeen-Arch Bridge. Then head to Mutianyu for a toboggan ride down the Great Wall, or make it rain in the Forbidden City and watch water pour from the carved stone dragons.

There are six places to explore. You can also row through the lotuses at Beihai Park, find courtyard No. 24 on Shijia Hutong, and follow the lanterns up the Great Wall at Simatai.

Play in English or Chinese, right in your browser. Take the guided tour or explore at your own pace.

## Play

[Download the project](https://github.com/ZhiyaoWen999/roam-beijing/archive/refs/heads/master.zip), extract the ZIP, and open **index.html** in a current desktop browser with hardware acceleration. Keep the files together. You can play offline.

The globe button changes the language without resetting your view. Each completed activity earns a stamp. Stamps and language preferences stay in your browser when local storage is available.

| Action | Controls |
| --- | --- |
| Move or row | WASD, arrow keys or the touch pad |
| Look around | Drag or use Q and E. Scroll to zoom. |
| Switch places | M |
| Pause or resume the current tour | G |
| Toggle the six-stop tour | L |
| Change weather or time | T |
| Switch view | V |
| Restart the current place | R |
| Hide the interface | F |
| See instructions or model sources | H or I |
| Slow the toboggan | Hold S, Space or Brake |

## What comes from the map?

The horizon at each stop uses Copernicus GLO-30 surface heights. Each profile has 103 distances and 600 bearings, reaching 19.5 km. These samples include trees and rooftops.

At the Summer Palace, the bridge follows its OpenStreetMap alignment. The lake, South Lake Island and 11 building footprints also come from OpenStreetMap. The bridge model uses published dimensions of 150 m by 8 m. The boat and bridge were built in Blender.

The other walks and rides are shorter interpretations of the real sites. The buildings, water, weather and time of day are artistic reconstructions. Press **I** to see how a place was built, inspect the terrain profile or download the lake geometry.

## Develop

All runtime files are included. The game uses Three.js r179. WebGL 2 is the default backend. Add `#gpu` to try WebGPU or `#safe` for simplified graphics. Append `?lang=en` or `?lang=zh` to choose a starting language.

| File | Purpose |
| --- | --- |
| [game.js](game.js) | Six scenes, controls, camera, tour, English and Chinese text, materials and rendering |
| [index.html](index.html) and [style.css](style.css) | Interface and layout |
| [resources.js](resources.js) | Compressed mesh buffers, terrain, site geometry and RGBE skies |
| [build_model.py](build_model.py) | Blender 3.6 script for the bridge and boat |
| [geo.py](geo.py) | Terrain sampling and shoreline projection |
| [bundle.mjs](bundle.mjs) | Optional offline packaging and asset tools |

To make a single portable HTML file, run `node bundle.mjs` with Node.js 18 or newer. The result is `dist/Beijing.html`.

To work on the assets, run `node bundle.mjs unpack` in a fresh checkout. Edit the files in `assets/`, then run `node bundle.mjs pack` to update the resource file. The three sky images are uncompressed 1024 × 512 RGBE buffers. Each height grid contains signed little-endian 16-bit offsets in quarter meters. The origin height is in `relief.json`. See [data and model notes](NOTICE.md) for the optional regeneration steps.

## License

The original code and models are available under the [MIT License](LICENSE). Third-party code and datasets retain their own licenses. See [credits and sources](NOTICE.md).

Map data © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright) under ODbL 1.0. Terrain produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved. The organisations in charge of the Copernicus programme by law or by delegation do not incur any liability for any use of the Copernicus WorldDEM-30.

