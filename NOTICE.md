# Credits and data sources

## Original work

The game code, Blender model generator, bridge, boat, procedural geometry and material generation are released under the [MIT License](LICENSE). The six JPG files are in-game views. They show the terrain and sky data credited below. Links to real photographs open the original publishers’ sites.

## Runtime

[Three.js r179](https://github.com/mrdoob/three.js/tree/r179) is bundled as `three.min.js` with a local wrapper for the two renderer backends. Copyright © 2010–2025 three.js authors. See [LICENSE-THREE.txt](LICENSE-THREE.txt).

## Elevation

The six elevation grids were produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved. The organisations in charge of the Copernicus programme by law or by delegation do not incur any liability for any use of the Copernicus WorldDEM-30.

[Copernicus DEM description and licensing](https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM) · [GLO-30 public dataset](https://registry.opendata.aws/copernicus-dem/)

The source tiles used by the sampling script are

- [N39_00_E116](https://copernicus-dem-30m.s3.amazonaws.com/Copernicus_DSM_COG_10_N39_00_E116_00_DEM/Copernicus_DSM_COG_10_N39_00_E116_00_DEM.tif)
- [N40_00_E116](https://copernicus-dem-30m.s3.amazonaws.com/Copernicus_DSM_COG_10_N40_00_E116_00_DEM/Copernicus_DSM_COG_10_N40_00_E116_00_DEM.tif)
- [N40_00_E117](https://copernicus-dem-30m.s3.amazonaws.com/Copernicus_DSM_COG_10_N40_00_E117_00_DEM/Copernicus_DSM_COG_10_N40_00_E117_00_DEM.tif)

## Shorelines and buildings

© [OpenStreetMap contributors](https://www.openstreetmap.org/copyright). The derived map database is available in [lake.json](lake.json) under the [Open Database License 1.0](https://opendatacommons.org/licenses/odbl/1-0/). The same data is included in the game and can be exported from the sources panel.

- [Kunming Lake](https://www.openstreetmap.org/relation/2308772)
- [South Lake Island](https://www.openstreetmap.org/relation/2308773)
- [Bridge alignment](https://www.openstreetmap.org/way/187196435)
- [Bridge dimensions from the Beijing Municipal Administration Center of Parks](https://gygl.beijing.gov.cn/whgy/whgy_wsgc/201912/t20191206_885494.html)

The anchor is a WGS84 longitude and latitude. Coordinates are in local meters. Positive x runs toward the island. Positive z points toward the northeast bank. For a local point (x, z), east is `axis[0] * x + axis[1] * z` and north is `axis[1] * x - axis[0] * z`.

## Sky maps

Poly Haven provides [Qwantani Sunset](https://polyhaven.com/a/qwantani_sunset_puresky), [Qwantani Afternoon](https://polyhaven.com/a/qwantani_afternoon_puresky) and [Qwantani Dusk 2](https://polyhaven.com/a/qwantani_dusk_2_puresky) under [CC0](https://polyhaven.com/license). They supply light and sky colors. They were photographed outside Beijing.

## Optional regeneration

The packaged inputs are sufficient to run and modify the game. To regenerate the meshes or grids, first run `node bundle.mjs unpack`. Work in a separate empty directory to keep generated files away from your working copy.

1. For the bridge and boat, run Blender 3.6 in background mode with `blender -b --factory-startup --python /path/to/build_model.py`. The script starts an empty scene and writes `kunming.blend`, `models.bin`, `models.json` and `arches.json`. Copy the three data files into `assets/`.
2. For the terrain and map, place the three GeoTIFFs above in `inputs/` under their original file names. Supply an OSM XML extract at `inputs/palace.osm` with the local building ways, bridge way 187196435, shoreline ways 43959793, 43959847 and 172899448, and their nodes. The script expects these particular way IDs and a two-node bridge. OpenStreetMap changes over time, so a newer extract may require adapting the IDs or geometry. Run `geo.py` with Python, NumPy and Pillow and copy `lake.json`, `relief.json` and `z0.raw` through `z5.raw` into `assets/`.
3. Back in the project root, run `node bundle.mjs pack`. Open `index.html` to inspect the result, or run `node bundle.mjs` for the single-file build.

