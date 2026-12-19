# Future city architecture

The original city.ts renderer, UTM frame, base data and camera remain in place. The future layer reads [proposals.json](../frontend/public/proposals.json) separately. Rebuild with `.venv\Scripts\python gis/scripts/sites.py` from the project root after the Phase 01 GIS build.

```mermaid
flowchart LR
 G[Unchanged GIS] --> C[Base batches]
 G --> S[Road offsets and exclusion checks]
 S --> P[Proposals and affected way IDs]
 P --> D[Instanced architecture]
 P --> M[Route animation]
 E[Hourly engine] --> V[Energy diagrams]
 E --> R[Command charts and exports]
 C --> W[One Three.js scene]
 D --> W
 M --> W
 V --> W
```

At intervals along roads the site generator tests oriented envelopes against buffered road, track, water, stream and green geometries. It rejects tagged religious building conflicts and keeps other proposed sites in each group at least 7 m apart. Candidate rectangles are design allocations. They do not establish ownership, permitted development, heritage clearance, foundation suitability, access or a feasible right of way.

The future overlay has 45 proposals. Twenty overlapping OSM way IDs are suppressed in the future index buffer and in streamed detail. Original arrays stay intact. The 2026 index restores the base. Ancillary landscaping, vehicles and street objects have no parcel-clearance guarantee.

Only one route receives micromobility detail at a time. District architectural batches use shared shapes and materials, with replacement and instance disposal on detail changes. The distant model retains the 38,581 original polygons except the selected redevelopment conflicts. The overlay is intentionally sparse.
