# CITYON — NASHIK 2050
## Phase 01 delivery record

**Status — Local prototype tested. Municipal acceptance remains open.** The geographic area is a reproducible urban study polygon. No confirmed sanctioned municipal vector was available. Prince Kumar is the credited developer.

### Delivery

The project is in `D:\Project\CityON`. Launch with `Launch-CITYON.cmd` or run `npm.cmd --prefix frontend run dev -- --host 127.0.0.1`. See [README](../README.md) for controls and reconstruction.

The local dataset covers 159.78 km². It includes 38,581 building polygons from 38,578 ways, 12,658 road sections from 12,553 ways, 47 water polygons, 177 green polygons, 157 industrial areas and 22 rail sections. The model renders 13 public destinations with selected eye-level stops, shadowed local details, bridges, rail, stepped river edges, building types and adjacent vegetation.

© OpenStreetMap contributors under ODbL and Mapzen terrain inputs are documented in the [register](GIS_DATA_REGISTER.md). [Accuracy results](GEOGRAPHICAL_ACCURACY_REPORT.md) distinguish internal processing fidelity from independent corroboration. Only 36 heights were read directly. Levels informed 9,106 estimates and 29,439 defaults use typology. The independent station site is 23.59 m from its OSM anchor. The control points represent different features.

### Checks and evidence

TypeScript, Vite production build, standalone design interfaces, geometry assertions, reduced-motion production smoke test and the [browser harness](../gis/scripts/browser.py) passed. The five scroll poses matched in both directions. No browser errors were recorded. The benchmark measured 84.06 application renders/s on Intel UHD at a final 0.8 pixel ratio. See [sampling limits](PERFORMANCE_REPORT.md).

[Evidence folder](../evidence/phase01) contains 28 screenshots, [machine output](../evidence/phase01/browser.json) and [17.24 s browser recording](../evidence/phase01/16-journey.webm). Files 01–03 cover the study overview, aerial and roads. Files 04–08 cover the river, Panchavati, Ramkund, College Road, Gangapur Road, Satpur, Ambad and Nashik Road. Files 09–14 cover controls, street inspection, confidence, [source comparison](../evidence/phase01/12-reference.png), desktop and mobile. Files 15-forward and 15-reverse cover 0, 25, 50, 75 and 100 percent.

### File inventory and handoff

The workspace started empty. New files include the root launcher, README and ignore rules, frontend package and lock, TypeScript configuration, HTML and src modules, 583 geographical JSON files, GIS scripts, lockfile, requirements and metadata, scenario contracts, documentation and evidence. Local dependencies, production output and raw extracts are excluded from future Git tracking. No unrelated projects were modified.

[Known limitations](KNOWN_LIMITATIONS.md) and [remaining checks](VALIDATION_PLAN.md) govern use. Phase 02 has [energy contracts](ENERGY_SIMULATION_DESIGN.md), an [overlay schema](../scenarios/contracts.ts) and [audio design](AUDIO_SYSTEM_DESIGN.md). The prototype is ready for design review. Municipal analysis requires new data and independent validation. No Phase 02 development or publication was initiated. Actual weekly usage is unavailable.
