# CITYON | Nashik 2050

### Reimagining Nashik. Engineering tomorrow.

![Actual CITYON map and skyline](evidence/phase03/final/overview.jpg)

**An interactive 3D urban simulation and cinematic exploration of Nashik's sustainable future.**

![Actual cinematic walkthrough, compressed preview](evidence/city-release/city-preview.gif)

[Watch the walkthrough](evidence/city-release/walkthrough.mp4) · [Technical report](docs/PHASE03_REPORT.md) · [City command centre](docs/COMMAND_CENTRE_MANUAL.md) · [Release verification](evidence/city-release/smoke.json)

This independent portfolio project combines a local 3D city study with conceptual future architecture and synthetic electrical-energy models. It is not an official city master plan or a digital twin connected to real infrastructure. The separate Open World gaming project is outside this repository; this application launches into the cinematic City journey.

## What you can explore

- Mapped roads, terrain, water, buildings and selected landmarks within a **provisional 159.78 km²** study extent.
- A 2026–2050 transformation with **45 conceptual buildings across eight districts**.
- Scroll-controlled aerial journeys, street-level routes, an interactive drone, weather and lighting, and cinematic architectural inspection.
- Energy, storage, transport and environmental dashboards in the engineering Command Centre. Scenario inputs and results can be exported locally.

| Godavari riverfront | Engineering Command Centre |
| --- | --- |
| ![Actual riverfront rendering](evidence/phase03/final/river.jpg) | ![Actual engineering workspace](evidence/city-release/command.jpg) |

| Present-day study | Future concept |
| --- | --- |
| ![Actual before rendering](evidence/phase03/final/before.jpg) | ![Actual after rendering](evidence/phase03/final/after.jpg) |

All images and animations are captures of the actual application. Map data is © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), [ODbL](https://opendatacommons.org/licenses/odbl/1-0/); elevation courtesy of Mapzen and USGS upstream sources. See [data and asset rights](DATA_ATTRIBUTION.md).

## Architecture and technologies

```mermaid
flowchart LR
  A[OpenStreetMap and terrain inputs] --> B[GIS extraction and projection]
  B --> C[Bundled city geometry and local terrain tiles]
  D[Conceptual proposals and generated meshes] --> E[Three.js city scene]
  C --> E
  E --> F[WebGL2 renderer / journey camera]
  G[TypeScript energy scenario engine] --> H[Command Centre and CSV / JSON export]
  H --> E
```

TypeScript and Three.js provide rendering, camera movement, procedural architecture, materials and interaction; Vite builds the local application. Python and Node scripts prepare GIS data and validate scenario inputs. Browser Web Audio synthesizes ambience. No React, external AI runtime, backend or paid service is required.

## Install and run

Requirements: Node.js 24 with npm and a modern WebGL2 browser. Clone or download the repository ZIP on GitHub, extract it, and run from its root:

```powershell
git clone https://github.com/iamprince3/CITYON-Nashik-2050.git
cd CITYON-Nashik-2050
npm.cmd --prefix frontend ci
npm.cmd --prefix frontend run build
.\Launch-CITYON.cmd
```

If you downloaded the ZIP, skip the clone command and open PowerShell in the extracted folder. For development:

```powershell
npm.cmd --prefix frontend run dev -- --host 127.0.0.1
```

The launcher serves a local port and opens Chrome/Edge with a dedicated profile. Keep its terminal open. If WebGL fails, enable browser hardware acceleration; use Low or Accessible quality for lower-powered systems. Browser audio requires a gesture.

## Controls

| Mode | Controls |
| --- | --- |
| City journey | Scroll forward or backward through the cinematic stops. |
| Explore | Drag to orbit; wheel to zoom; Shift-drag to pan. |
| Walk | Select a district and Street view, W/S moves along the path, A/D changes heading. |
| Drone | WASD moves; Q/E changes altitude; drag to look. |
| Drive (city route demonstration) | W/S acceleration/brake and A/D steering; C changes camera. This is not the standalone racing game. |
| Timeline | Compare 2026, 2030, 2040 and 2050. |
| Engineering | Open Command Centre to run scenarios and export results. |
| Settings | Sound, weather, quality and replay. |

## Verified release checks

Fresh independent clone of the existing main commit on Windows: npm lockfile install, TypeScript compile and production Vite build succeeded. The launcher HTTP check passed. A fresh Chromium smoke test on RTX 3050 measured a 6.519-second first settled view (one observed run), advanced scroll progress from 0 to 0.1323 with a camera pose change, opened the Command Centre and observed no console/page errors. No Open World entry controls were present. Main bundle 769.76 kB (215.23 kB gzip); Vite issued a nonfatal chunk-size advisory.

[Actual smoke-test JSON](evidence/city-release/smoke.json) · [Fresh launch capture](evidence/city-release/launch.jpg) · [Fresh scroll capture](evidence/city-release/journey.jpg) · [Historical performance report](docs/PERFORMANCE_REPORT.md)

## Structure

- frontend/ — app source, pinned npm dependencies and bundled runtime geography/meshes.
- gis/ — source metadata, rebuild and geographic validation utilities.
- art/ — capture, procedural geometry and browser QA tools.
- scenarios/ — scenario contracts and validation.
- docs/ — methodology, controls, earlier technical reports and asset manifest.
- evidence/ — screenshots, compressed genuine captures and release verification output.

## Important limitations

Mapped geometry covers a study extent rather than a legally verified municipal boundary. Building elevations, facade details, future construction, energy demand and scenarios are estimates or synthetic. Crowd/traffic behavior is illustrative. The engineering computations are for academic comparison, not utility planning, regulatory compliance or actual grid control.

Raw GIS sources are not required to launch the included data. See [restore guide](RESTORE.md) for reconstruction notes. No source-code license is assigned by this publication; third-party data and assets retain their individual terms.

Developed by **Prince Kumar** · B.Tech Electrical Engineering, Sandip University, Nashik, Maharashtra, India · [GitHub profile](https://github.com/iamprince3).
