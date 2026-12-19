# Geographical accuracy

[Machine results](../gis/metadata/metrics.json) · [Source comparison](../evidence/phase01/12-reference.png)

| Check | Result | Interpretation |
|---|---|---|
| Boundary | 159.778 km² vs MPCB 267.48 km² | Area difference 107.70 km². No common polygon for intersection, containment or edge residuals. |
| Roads | 12,553 unique ways, 12,658 clipped segments, 2,256.23 km including paths and services | Maximum source-to-simplification Hausdorff distance 0.350 m before quantization. No independent completeness denominator. |
| Named Godavari | 17,661.47 m of line, 60.57 m outside mapped water polygons | Internal line-to-area agreement only. Banks and seasonal levels unverified. |
| Rail | 22 sections, 26.50 km including mapped platform geometry | Network geometry does not locate individual entrances. |
| Buildings | 38,578 ways yield 38,581 polygons, summed 10.717 km² | Sum can include overlaps. Substantial unmapped areas remain. No parcel denominator. |
| Height | 36 usable direct tags, 9,106 level estimates, 29,439 defaults | 38,545 polygons lack usable direct height. Tags are unverified in the field. |
| Terrain | Smoothed in-mask values 549.4–853.2 m on a 40 m grid | Original one arc-second spacing. No benchmark vertical residuals. |
| Numeric precision | Maximum UTM round trip 0.000046 m at selected points | Tests arithmetic only. Horizontal export rounds to 0.01 m. |

## Landmark comparisons

Nashik Road station node 794350354 lies 23.59 m from the [Rail Land Development Authority MFC site](https://rlda.indianrailways.gov.in/works/uploads/File/Nasik%20Road.pdf#page=11) at 19°56′53.76″ N, 73°50′31.67″ E. The project site and station node represent different targets.

Ramkund locality 4115262090 lies 21.74 m from the mapped river line and 88.02 m from the [Ramtirth approach](https://www.thenashikkumbhmela.com/ramkund/) at 20.008059° N, 73.792475° E. The alternative Ram Kund point 3051834900 lies 129.58 m from the river line. The locality is the navigation anchor. None of these observations fixes the bathing tank centroid. Independent same-target landmark errors remain unknown.

The comparison shows the same bridge crossings, bends and major junctions on the source and model sides. The model adds width, depth, stream ribbons and perspective. Both panels derive from OSM. They cannot establish real-world positional accuracy.

Validation checks polygon validity after export, containment within 3 cm numerical tolerance, triangle indices, station southeast of Dwarka, Satpur west of College Road, Ambad south of Satpur, selected street clearance and tile inventory. Six duplicate geometries were dropped. One rounded self-intersection required precision repair. No survey-grade claims are justified.


## Phase 02 preservation and municipal check

NMC publishes electoral [ward 2](https://nmc.gov.in/assets/admin/upload/download/nmcelection2025-26/2.pdf) and [ward 28](https://nmc.gov.in/assets/admin/upload/download/nmcelection2025-26/28.pdf) maps. These individual ward PDFs do not establish a licensed complete municipal vector for clipping. No proprietary base imagery was copied. The provisional study mask remains in use.

The original city.json SHA-256 was identical before and after development, 5DC0CE7E71618EE074D2608A8FD0EF390A076649298F91FAB5F59FF42CC8A961. The original geometry validation passed on all 38,581 polygons, 13 stops and 581 tiles. Proposal buffers do not alter river polygons, rail or road vectors. Matched College Road poses are recorded in evidence/phase02/03-before.png and 03-after.png. These tests verify continuity with the source, with no new independent accuracy claim.
