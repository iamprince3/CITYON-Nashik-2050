# CITYON — Nashik 2050

Prince Kumar · Private local build · Phase 03

[Launch on Windows](../Launch-CITYON.cmd) · [Gallery and films](../evidence/phase03/final/index.html) · [Controls and rebuild instructions](../README.md)

## College Road review

The [street](../evidence/phase03/final/street.jpg), [entrance](../evidence/phase03/final/entrance.jpg), [low angle](../evidence/phase03/final/low.jpg) and [aerial view](../evidence/phase03/final/aerial.jpg) show the same corridor at different distances. The architecture uses shaded glazing, perforated screens, shop displays, planted terraces and rooftop equipment. The [vehicle close-up](../evidence/phase03/final/vehicle.jpg) and [profile](../evidence/phase03/final/side.jpg) show the original shell, wheel openings and separate wheels. The gallery includes sunset and night inspections.

The visual result remains stylized. The near façades and vehicles are substantially more detailed than the earlier map. Repeated background buildings, sparse ground cover, simplified people, dark vehicle glass and occasional clipping are still visible. The strict realism target remains open. The shared assemblies are present across eight districts with 45 proposed buildings. [Known limitations](KNOWN_LIMITATIONS.md)

Blender was unavailable. No Blender installation was required. The editable [mesh generator](../frontend/art.mjs) builds metric section profiles, vehicle and character parts, and distance variants. The [manifest](ASSET_MANIFEST.md) documents material sources, the GLB checksum and the runtime assembly process. Walking follows prepared paths. [Driving](TRANSPORTATION_MODEL.md) uses a bounded lane on College Road.

## Recorded evidence

The separate reference recording mentioned in the brief was unavailable. The earlier [local walkthrough](../evidence/phase03/phase02/26-walkthrough.webm) supplied the comparison, sampled once per second across its duration.

The [walkthrough](../evidence/phase03/final/walkthrough.mp4) follows one continuous browser session. The [short film](../evidence/phase03/final/documentary.mp4) uses scripted cameras and captions in the live production scene. Both are 1600 × 900 at 25 fps with the application's synthesized stereo mix. The audio gain was adjusted for playback. Loading pauses can appear in the footage. The fleet inspection uses reduced motion for consistent angles.

## Validation

- [Preservation checks](../evidence/phase03/final/preservation.json) found 597 selected files unchanged against both backups. GIS checks covered 38,581 outlines, 581 tiles and 13 street anchors. The 159.78 km² study boundary remains provisional.
- [Numerical checks](../evidence/phase03/final/evidence/phase02/math.json) recorded 18,820 checks and a maximum residual of 1.82 × 10⁻¹². CSV and JSON exports matched the earlier samples byte for byte. The energy study represents one synthetic district.
- [Production checks](../evidence/phase03/final/checks.json) covered the reversible journey, districts, travel controls, weather and engineering. No browser errors were logged. In 154 paired stopped observations, wheel rotation and position stayed fixed.
- The [performance report](PERFORMANCE_REPORT.md) records 48.04 rendered updates per second at the College Road sidewalk on the RTX 3050 in headless Chrome. The default probe selected Intel UHD. Confirm the active adapter in the running window's settings. The launcher passed its loopback preview check.
