# CITYON — NASHIK 2050

REIMAGINING NASHIK. ENGINEERING TOMORROW.

Prince Kumar · Private local project · Phase 03

[Launch on Windows](Launch-CITYON.cmd) · [Walkthrough](evidence/phase03/final/walkthrough.mp4) · [Documentary](evidence/phase03/final/documentary.mp4) · [Rendered views](evidence/phase03/final/index.html) · [Delivery notes](docs/PHASE03_REPORT.md)

The mapped study covers a provisional 159.78 km² area of Nashik. The 2050 layer proposes 45 buildings across eight districts. Architecture, street activity and infrastructure are illustrative. The 24-hour power study uses synthetic inputs.

## Launch on Windows

Double-click **Launch-CITYON.cmd**. Keep its console open while exploring. Stop the server with Ctrl+C. The launcher serves the built application on 127.0.0.1 and prints the local address. It uses Node.js and the installed frontend dependencies. If dependencies are missing it runs the locked npm install. A missing build triggers an automatic build.

Chrome or Edge opens in a dedicated profile under `%LOCALAPPDATA%\CITYON`. The launcher requests the high-performance GPU and Direct3D 11 for this window. Check the renderer in **☰**. Your usual browser profile can use a different adapter. A scenario saved in another browser profile stays there.

## Explore Nashik

| Experience | Controls |
|---|---|
| 2050 journey | Scroll down to travel or up to retrace the camera path. The opening shows College Road. The journey visits the present-day river before moving through the proposals. |
| Explore | Drag to orbit, Shift-drag to pan and turn the wheel to zoom. Select a destination at the lower left. **Journey** returns to the opening. |
| Walk | Choose a future district and use Street view or Walk. W/S follows the path. Drag or use A/D to look around. Choose Godavari · Ramkund for the riverside path. |
| Drive | Select Drive at the upper right. W accelerates, S brakes and reverses, A/D steers within a reserved College Road lane. Arrow keys work too. C changes the chase camera. |
| Vehicle view | Inspect the parked sedan on College Road. Drag between front, side and rear, then zoom with the wheel. |
| Drone | WASD moves, Q/E descends or climbs and dragging tilts and turns the lens. |
| Return | R resets Walk, Drive, Drone or Vehicle view. Esc returns to the district. |
| Timeline | The end buttons and slider switch 2026, 2030, 2040 and 2050. |
| Sound and settings | Sound enables synthetic spatial sound. ☰ contains master and environment levels, walking speed, quality, lighting, weather, replay and overview. Open Layers while settings are visible for data confidence and source comparison. |
| Engineering | Open the twelve workspaces, run scenarios and download CSV or JSON. Energy and Demand map display the selected hour. |

[Command Centre](docs/COMMAND_CENTRE_MANUAL.md) · [Research results](docs/RESEARCH_RESULTS.md) · [Performance](docs/PERFORMANCE_REPORT.md) · [Asset manifest](docs/ASSET_MANIFEST.md) · [Limitations](docs/KNOWN_LIMITATIONS.md)

## Rebuild the application

Run these commands from the project root in PowerShell. Use Node.js 24 and the included lockfile. The first command is needed for a clean dependency install only. Rebuild after editing source or regenerating assets. For live development use `npm.cmd --prefix frontend run dev -- --host 127.0.0.1`.

```powershell
npm.cmd --prefix frontend ci
npm.cmd --prefix frontend run build
.\Launch-CITYON.cmd --check
```

The metric asset sources and rebuild steps are in the [asset manifest](docs/ASSET_MANIFEST.md). Existing data and meshes are included.

## Rebuild the geography

Tested with Python 3.14, Node 24 and Chrome. Run from the root. GIS source files remain local. Download verifies pinned hashes and reuses matching files. The dated Geofabrik URL may eventually expire. Retain the original raw files for exact replay. Treat any newer snapshot as a new analysis.

```powershell
python -m venv .venv
.venv\Scripts\python -m pip install -r gis/requirements.txt
npm.cmd --prefix gis ci
.venv\Scripts\python gis/scripts/download.py
node gis/scripts/extract.cjs
.venv\Scripts\python gis/scripts/build.py
.venv\Scripts\python gis/scripts/validate.py
.venv\Scripts\python gis/scripts/sites.py
.venv\Scripts\python art/landscape.py
npm.cmd --prefix frontend run build
```

The source polygon, projection and anchor IDs are in [extent.json](gis/metadata/extent.json). [Metrics](gis/metadata/metrics.json) are rebuilt with the city. For browser evidence use an installed Chrome, run `.venv\Scripts\python -m playwright install ffmpeg` if needed and follow the [test plan](docs/VALIDATION_PLAN.md).

## Verify the local build

The browser scripts use Python with Playwright and installed Chrome. Video capture also needs the Playwright FFmpeg executable and imageio-ffmpeg. The verification wrapper starts a temporary private server on port 5196. Run one browser script at a time. Repeating these commands refreshes the corresponding files in `evidence/phase03/final`. The regression wrapper routes the earlier browser tests to their compatibility view.

```powershell
.venv\Scripts\python gis/scripts/validate.py
Push-Location evidence/phase03/final
try { node --experimental-strip-types ../../../scenarios/validate.mjs } finally { Pop-Location }
python art/gpu.py
python art/verify.py regression
python art/verify.py qa
python art/verify.py review
python art/verify.py capture
python art/verify.py capture documentary
```

## Credits

© [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), ODbL. Terrain from Mapzen and [upstream elevation providers](https://github.com/tilezen/joerd/blob/master/docs/attribution.md). See the [asset manifest](docs/ASSET_MANIFEST.md). No software license is assigned. No public deployment or GitHub publication.
