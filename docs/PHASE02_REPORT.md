# CITYON — NASHIK 2050
## Phase 02 local delivery · Prince Kumar

**Engineering and browser gates passed. Architectural acceptance is partial.** The selected corridors are detailed conceptual studies. The overall model remains stylized, especially from the street. There was no separate architectural reference image attached for direct matching. No Phase 03 work or public release was started.

### Launch

From D:\Project\CityON run [Launch-CITYON.cmd](../Launch-CITYON.cmd) or `npm.cmd --prefix frontend run dev -- --host 127.0.0.1`. Open the local URL shown by Vite. Stop with Ctrl+C. No scientific backend is required. Dependencies must be present or installed using npm. See the [README](../README.md).

### Delivery status

| Area | Status | Evidence |
|---|---|---|
| GIS preservation | Passed within provisional extent | Original city hash unchanged. Geometry checks passed. [Municipal limitation](GEOGRAPHICAL_ACCURACY_REPORT.md) |
| Showcase | Implemented, visual target partial | [College Road before](../evidence/phase02/03-before.png) and [after](../evidence/phase02/03-after.png), [street](../evidence/phase02/11-walk.png). Estimated massing gains shading, glazing, planted balconies, PV and moving vehicles. |
| Districts | Eight selective studies | [District register](NASHIK_2050_DESIGN.md). 45 proposed envelopes and 20 affected base way IDs. Strongest detail around College and Gangapur roads. |
| Architecture | Ten procedural families | [Asset system](ARCHITECTURAL_ASSET_SYSTEM.md). Repeated modules and approximate materials remain. |
| Exploration | Implemented with constrained walking | Original Journey, extended journey, Explorer, Drone, Walk, timeline, X-ray, Blueprint, Energy, Demand map, Simulation, Command and Quick view. [Controls](CITY_TRANSFORMATION_ENGINE.md) |
| Transport and industry | Illustrative | [Short virtual routes](TRANSPORTATION_MODEL.md), shuttle, buses, logistics and pallet motion. No real dispatch, factory interiors or traffic telemetry. |
| Environment | Implemented | Daylight presets, sunrise, sunset, night, haze, cloud, local rain and linked visual hour. Engineering weather is independently editable. |
| Engineering | Synthetic implementation passed | [Models](URBAN_ENERGY_MODELS.md), [case engine](SCENARIO_ENGINE.md), [validation](ENERGY_VALIDATION.md) and [results](RESEARCH_RESULTS.md). |
| Command Centre | All 12 workspaces exercised | [Operator manual](COMMAND_CENTRE_MANUAL.md). Inputs, save/load, comparison, charts, [CSV](../evidence/phase02/export.csv) and [JSON](../evidence/phase02/export.json) verified. |
| Unsupported | Outside validated scope | Official boundary, actual utility data, survey accuracy, collision-safe open-world navigation and photographic realism. [Limitations](KNOWN_LIMITATIONS.md) |

### Numerical results

Default daily requested energy was 15,741.10 kWh in every case. Baseline, Renewable and Intelligent imported 15,741.10, 6,942.77 and 4,385.45 kWh respectively. Operating costs were ₹125,928.77, ₹52,170.88 and ₹33,431.58. Operational emissions were 11,176.18, 4,929.37 and 3,113.67 kg CO₂e. The intelligent case curtailed 149.14 kWh. No default load was unserved. With the 280 kW import cap even the intelligent case left 894.99 kWh unserved. These are example scenarios only.

The independent checks recorded 18,820 comparisons across eight input profiles, with maximum error 1.82 × 10⁻¹² and rejection of 14 invalid configurations. Browser and Node numerical outputs agreed within 10⁻⁶. CSV and JSON matched across 72 hourly rows. Sector weights sum to delivered map allocation of requested load. Battery gauge and PV display were tested against the numerical row.

### Verification

The production build and TypeScript passed with a chunk-size advisory. The classic five-stop browser regression passed. Ten extended poses matched in both directions. Navigation covered all 13 selectors, mobile reduced motion and a production tablet smoke check. No monitored console errors occurred in the two automated runs.

[Performance record](PERFORMANCE_REPORT.md) · Intel UHD Graphics, 1366 × 810, 75.37 observed application frames/s at final pixel ratio 0.8, median 13.7 ms and p95 27.9 ms. No RTX measurement.

[Evidence directory](../evidence/phase02) contains 52 numbered PNG captures and five prototype JPEGs, plus the original regression rerun in its own subfolder. The [walkthrough](../evidence/phase02/26-walkthrough.webm) decoded in Chrome at 1366 × 810 for 25.48 seconds. [Browser data](../evidence/phase02/browser.json) and [numerical report](../evidence/phase02/math.json) preserve the measurements.

### Change inventory

Added frontend/src/design.ts, future.ts, mobility.ts, energy.ts, systems.ts, panel.ts, studio.css and frontend/public/proposals.json. Added gis/scripts/sites.py, prototype.py, phase02.py and scenarios/validate.mjs, the Phase 02 evidence directory and eleven new design, validation and handoff documents including this report. Updated frontend/index.html, frontend/src/main.ts, city.ts, the regression output path option in gis/scripts/browser.py, launcher, README, geographic accuracy, performance, limitations and asset notices. Phase 01 source geography and original evidence remain unchanged.

The sibling review found EON battery semantics use MW, a separate schema and standing loss. CITYON uses AC kW and explicit one-hour storage reconciliation without standing loss. The local implementation avoids transferring unvalidated dependencies. AQUORA and ROBOTKING were not imported. Other named projects were unavailable as sibling folders. No private code was copied or changed.

### Readiness

The software is ready for local review. Resolve visual acceptance and the open geographic questions before treating it as a validated municipal model. Usage percentage was unavailable. No paid service, GitHub publication, external deployment, license assignment or automatic Phase 03 start occurred.
