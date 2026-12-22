# CITYON — NASHIK 2050 | Asset manifest

Private local project by Prince Kumar. Inventory checked on 16 December 2026. The redistribution entries describe upstream permissions. The 16 December inventory preceded owner-authorized public showcase preparation on 22 December. No public license has been assigned to the project’s original assets or software.

## Local texture and light sources

These five Poly Haven listings each identify the author and the CC0 license. [Poly Haven’s asset terms](https://polyhaven.com/license) allow modification and redistribution of the asset files, including in commercial projects. Those terms cover the downloaded assets independently of the surrounding CITYON work.

All nine files live in [frontend/public/art](../frontend/public/art). Each texture stem represents two 1,024 × 1,024 JPEGs with suffixes `_diff.jpg` and `_nor_gl.jpg`. [assets.ts](../frontend/src/assets.ts) decodes the colour map as sRGB and the OpenGL normal map as linear data. No meshes are included in these files.

| Asset and source | Author | Local file or stem | Use and changes | License and public redistribution |
|---|---|---|---|---|
| [Kloppenheim 06](https://polyhaven.com/a/kloppenheim_06) | Greg Zaal | `sky.hdr`, 1,024 × 512 RGBE | Renamed 1K HDR. Environment lighting and material reflections. The visible sky and Nashik horizon are generated separately. | CC0, yes |
| [Asphalt 02](https://polyhaven.com/a/asphalt_02) | Rob Tuytel | `asphalt_02` | Road decks. UV repetition, wear tint and weather-dependent roughness in the renderer. | CC0, yes |
| [Pavement 02](https://polyhaven.com/a/pavement_02) | Charlotte Baglioni, photography. Dario Barresi, processing. | `pavement_02` | Paving and forecourts. Reduced normal strength on corridor paths. | CC0, yes |
| [Concrete Wall 004](https://polyhaven.com/a/concrete_wall_004) | Charlotte Baglioni, photography. Dario Barresi, processing. | `concrete_wall_004` | Masonry and background façades. Also tinted brown for fine relief on trunks. | CC0, yes |
| [Brown Mud Leaves 01](https://polyhaven.com/a/brown_mud_leaves_01) | Rob Tuytel | `brown_mud_leaves_01` | Terrain detail blended with procedurally varied soil and grass colour. | CC0, yes |

## Original mesh library

[art.mjs](../frontend/art.mjs) is the editable source for [city.glb](../frontend/public/art/city.glb). All entries below are original CITYON project designs with no general reuse license. They use material colours and shared environment lighting with no embedded images. The compiler writes metric geometry, indexed faces, UV coordinates and material groups. It removes degenerate triangles, checks finite attributes and generates near and distant vehicle variants. The binary contains 118 meshes and 167,332 triangles across all alternatives, including parts used multiple times at runtime.

| GLB group | Near triangles | Far triangles | Construction and intended use |
|---|---:|---:|---|
| Saloon | 23,864 | 2,388 | Electric sedan, parked example and drivable vehicle. Curved section loft, inset glazing, arch cutouts, split lamps, mirrors, panel lines and illustrative MH 2050 plate. |
| Crossover | 24,494 | 2,388 | Electric SUV with a raised belt line, larger wheel wells and roof rails. |
| Hatch | 23,886 | 2,388 | Compact EV with its own shorter body sections, wheelbase and contact radius. |
| Bus | 20,082 | 2,336 | Public transport with left boarding doors, glazed sides and roof equipment. |
| Van | 18,006 | 2,464 | Urban service vehicle with enclosed cargo panels and separate cab glazing. |
| Metro | 23,218 | 2,336 | Conceptual elevated passenger car with a longer shell and window bays. |
| Scooter | 4,830 | 1,238 | Electric step-through with saddle, steering head, fork and seated helmeted rider. |
| Wheel, ScooterWheel | 2,520 each | 280 each | Independent spun tyres, split spokes, rotor and hub. Two wheels on the scooter, four on the other models. Counts above exclude wheels. |
| Torso, Leg, Shin, Arm | 2,802 / 168 / 372 / 534 | Shared parts | Original pedestrian. Two of each limb part, articulated hips, shoulders and knees. |
| Hair, ShortHair, Beard | 384 / 896 / 140 | Shared parts | Alternate character details. |
| Kurta, Pack | 998 / 356 | Shared parts | Draped clothing and backpack options. |
| Jali | 1,164 | Omitted at distance where appropriate | Perforated terracotta screen made from a cut profile, instanced on façades. |

Each vehicle points along local +X with +Y up. Exported dimensions, half-wheelbase, track offset and radius define a simplified envelope and pivot locations. [assets.ts](../frontend/src/assets.ts) assembles wheel groups with uniform scale and replaces the shell paint with a clearcoat material. It selects the distant body at 44 m, or 72 m for bus and metro, and distant wheels at 27 m, with hysteresis. [mobility.ts](../frontend/src/mobility.ts) samples the road at the wheels and drives steering and spin. [corridor.ts](../frontend/src/corridor.ts) limits the driven car to a supported lane. Glass is tinted and opaque. Interiors, character faces and route displays are simplified.

## Generated environment and sound

The following source files in [frontend/src](../frontend/src) are original CITYON project work. No public redistribution grant applies to that work. The linked geographic and material inputs keep their own terms. Counts describe components before instancing. The visible totals depend on the camera, district, year and quality settings.

| Asset and source | Complexity and textures | How it is used |
|---|---|---|
| [Architecture](../frontend/src/frontage.ts) and [assembly system](../frontend/src/design.ts) | Four detail levels across 45 proposed sites. Repeated panels, posts, cut screens, swept slabs and lathed details. 1,024 × 4,096 shop sign atlas and 256 × 512 wood grain generated on canvas. | District-specific entrances, retail, shading, rooflines, glazing, terrace gardens and solar installations. Room depth is a shader effect. Shop names are illustrative. |
| [Trees and ground cover](../frontend/src/grove.ts) | Two spline trunk templates of 1,192 triangles each. 53 near or 12 distant foliage cards of 8 triangles each. Up to 17 additional cards at the base. Generated 512 × 512 leaf texture and 64 × 64 contact mask. | Seeded size, crown colour, branching and wind variation. Planting is illustrative. |
| [Streets](../frontend/src/streets.ts) | Road deck uses 24 triangles per segment of at most 1.12 m, plus kerbs, footpaths, markings, drains and fixtures. Generated 768 × 224 signs and 128 × 128 light and contact masks. | Projected routes with smoothed corners and terrain-following strips. Roadside details represent future designs. |
| [River](../frontend/src/river.ts) and [public spaces](../frontend/src/future.ts) | Source polygon and stream meshes, animated normals and a 768 × 432 local reflection target. Two bridge ribs of 840 triangles each. | Ramkund reflection plane, angle-dependent reflection, promenade furniture, pedestrians and a conceptual footbridge. |
| [Sky and terrain surround](../frontend/src/atmosphere.ts) | 960-triangle sky dome, two-triangle surround and procedural clouds. Rain uses 5,100 animated streaks near the lens. | Illustrative horizon beyond the study boundary, atmosphere and lighting. |
| [Spatial audio](../frontend/src/sound.ts) | 22 positional channels using filtered oscillators and a six-second generated noise buffer at the browser’s sample rate. No imported recordings or meshes. | Speed-responsive motor and tyre sound, moving air, river, rain, birds, mechanical and transit ambience. Synthesized locally. |
| [CITYON mark](../frontend/index.html), [engineering diagrams](../frontend/src/systems.ts) and [controls](../frontend/src/panel.ts) | Inline SVG, system fonts, charts and procedural 3D overlays. No packaged font files. | Navigation and optional engineering displays of simulated values. |

## Geographic data and supporting software

- **Nashik vectors.** © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), sourced via [Geofabrik Western Zone](https://download.geofabrik.de/asia/india/western-zone.html). [Geography](../frontend/public/geography) includes projected and clipped roads, water, rail, 38,581 building outlines, reference paths and 581 tiles. [city.ts](../frontend/src/city.ts) generates terrain, extrusions and illustrative marker details. Public reuse of the vector database is conditional on the [ODbL](https://opendatacommons.org/licenses/odbl/1-0/). Retain attribution and applicable share-alike and derivative database access obligations.
- **Elevation.** [Mapzen Terrain Tiles](https://registry.opendata.aws/terrain-tiles/) from N19E073 and N20E073, resampled into a 471 × 326 display grid. GMTED2010 and SRTM data courtesy of the U.S. Geological Survey. These inputs are public domain. Retain [Mapzen and upstream source credits](https://github.com/tilezen/joerd/blob/master/docs/attribution.md) and check the provider terms for any redistribution of the composite. Exact per-pixel provenance varies. See the [GIS register](GIS_DATA_REGISTER.md).
- **Design and landscape data.** [proposals.json](../frontend/public/proposals.json) combines conceptual site envelopes with eight OSM-derived routes. [land.json](../frontend/public/art/land.json) includes 15,251 planting candidates and 2,228 path samples at 13 anchors, derived by [landscape.py](../art/landscape.py). Retain ODbL obligations on derived vector data. The study polygon is provisional. The original private design proposals have no public license.
- **Runtime and tools.** [Three.js](https://github.com/mrdoob/three.js/blob/dev/LICENSE), © 2010–2026 three.js authors, MIT. Redistribution requires its copyright and permission notice. Loaders, exporters, geometry helpers and rendering use the installed distribution. Preserve its bundled third-party notices. [Frontend dependencies](../frontend/package-lock.json), [PBF tooling](../gis/package-lock.json) and [Python tooling](../gis/requirements.txt) retain their individual licenses.
- **Local evidence.** [Screenshots and recordings](../evidence) use the same geodata and project assets. Preserve source credits with captures. The owner authorized selected showcase captures on 22 December, subject to audit.

## Rebuild and inspect

The local assets are already built. To regenerate the mesh library and print dimensions and triangle counts, run the following in PowerShell from the project root with the locked frontend dependencies installed.

```powershell
Push-Location frontend
try { node art.mjs } finally { Pop-Location }
Get-FileHash -Algorithm SHA256 frontend/public/art/city.glb
```

The inspected binary is 4,858,076 bytes with SHA-256 `fa71b80060707246c6f02015d671dacb48fc66e7f3bc00db1220098ba153ba8b`. To regenerate planting and walk samples from the existing city and proposals, run `.venv\Scripts\python.exe art\landscape.py`. Neither regeneration step requires Blender, external asset retrieval or a public service.

After regeneration, open the local application, visit College Road and inspect the parked car from both ends, the side and a three-quarter view. Check steering and wheel contact in motion, foliage in backlight, the entrance and street shadows at different times of day. Verify the water reflection near Ramkund and compare distant silhouettes with the near models.

