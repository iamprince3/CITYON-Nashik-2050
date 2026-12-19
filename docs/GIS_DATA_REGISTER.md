# GIS data register

Acquired 15 December 2026. Exact inputs are pinned by SHA-256 in [download.py](../gis/scripts/download.py). Source coordinates use WGS84 longitude and latitude. All rendered products use translated UTM 43N. See [projection](COORDINATE_SYSTEMS.md).

| Data and rights | Coverage and processing | Confidence and limits |
|---|---|---|
| [Geofabrik Western Zone](https://download.geofabrik.de/asia/india/western-zone.html), snapshot western-zone-261214.osm.pbf, © OpenStreetMap contributors [ODbL](https://www.openstreetmap.org/copyright) | Regional transport file → Nashik candidate window → polygon clip. Roads, rail, named points, public transport, water, leisure, land use and building ways. | VERIFIED for mapped source geometry only. Volunteer coverage varies. ESTIMATED road widths, surface treatments and derived heights. |
| [AWS Terrain Tiles](https://registry.opendata.aws/terrain-tiles/), Mapzen Skadi N19E073 and N20E073, [source terms](https://github.com/tilezen/joerd/blob/master/docs/attribution.md) | 73–74° E, 19–21° N. Signed big-endian HGT, 3601² samples per tile. Public US elevation inputs include SRTM and GMTED2010. Preserve provider credits. | VERIFIED sample grid, ESTIMATED smoothed display. Mosaic provenance varies by pixel. No vertical control survey. |
| [Study polygon](../gis/metadata/extent.json), original project selection, private, no software or general reuse license granted | 73.695–73.864° E, 19.936–20.047° N. WGS84 vertices projected before intersection. | ESTIMATED. No official edge claim. |
| [Model data](../frontend/public/geography), OSM-derived vector database under ODbL, elevation terms above | city.json, reference.json and 581 local tile files. Reference retains original way paths near Panchavati after projection and rounding. | VERIFIED source-derived paths, ESTIMATED extrusions and styling. CONCEPTUAL reserved for later scenario overlays. |

Keep OSM attribution with maps and captures. Future public use must retain license notices and make the adapted database or qualifying change files available under ODbL as applicable. Source references in the accuracy report are comparison points only. No restricted ward archive, proprietary basemap, utility data or commercial 3D tiles are included.
