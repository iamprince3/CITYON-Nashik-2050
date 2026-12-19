# City model architecture

```mermaid
flowchart LR
 P[Regional OSM PBF] --> W[Nashik candidate ways and nodes]
 W --> U[UTM 43N translation]
 U --> C[Study clip and validity repair]
 C --> S[Deduplication and simplification]
 S --> T[Triangulation and 500 m index]
 H[Two HGT tiles] --> M[40 m sampled surface]
 M --> B[City JSON]
 T --> B
 T --> D[Nearby detail tiles]
 U --> R[Unsimplified comparison paths]
 B --> V[Three.js scene]
 D --> V
 R --> A[Comparison canvas]
```

Node streams PBF records. Python projects arrays with utm, uses Shapely for spatial operations and Earcut for polygon triangles. The working window is larger than the display to retain crossing ways. Inputs, origin and scripts are local. The build is deterministic for fixed files and dependencies.

The frontend uses TypeScript, Vite, CSS and a single Three.js context. A small DOM control layer avoids a second renderer and scroll engine. The separate comparison is a 2D canvas. No backend service is needed.

* The base JSON includes all lightweight outlines and a DEM. Building draw batches use kilometre cells. Frustum culling rejects off-camera batches. Near tiles contain footprint records needed for windows, trees and street furniture. Only the active neighbourhood produces instances. A generation counter discards stale tile responses.
* Layer groups share materials. Instance buffers are disposed when switching areas. The base scene lasts for the page lifetime. Shadow and detail cutoffs limit close-range cost. Rendering pauses when hidden and while unchanged. A low frame cadence reduces pixel ratio to a floor of 0.8.
* Confidence swaps vertex colours on the base buildings and hides generated details. No conceptual overlay is active. Direct tags signify recorded values only.
* [Scenario interfaces](../scenarios/contracts.ts) separate geometric overlays and energy inputs. Source IDs should include element type when joining future edits. Reject mismatched origins or missing review metadata before applying a change.
