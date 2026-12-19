# Reversible journey

The [current opening journey](../frontend/src/main.ts) has ten stops. It opens above College Road, revisits the present-day Godavari and approaches the future riverfront. The route continues through Gangapur Road, College Road, Satpur, Nashik Road and Ambad, ending over Central Nashik at dusk and night. Scroll back to revisit earlier poses. The [continuous walkthrough](../evidence/phase03/final/walkthrough.mp4) follows this route and then switches to interactive controls. The [documentary](../evidence/phase03/final/documentary.mp4) uses separate scripted camera moves in the same scene.

## Original five-stop journey

Native scroll spans four viewport heights. Divide scroll offset by available travel, clamp to [0,1], multiply by four and interpolate adjacent poses with 3t² − 2t³. The interpolation has zero endpoint velocity. Reduced motion snaps to the nearest checkpoint.

| Progress | Target x,z in metres | Orbit range | FOV | Emphasis |
|---|---|---|---|---|
| 0% | −850, 1420 | 18,900 m desktop | 47° | Urban study extent |
| 25% | 264, −787 | 1,730 m | 43° | Godavari and bridges |
| 50% | 379, −737 | 365 m | 49° | Panchavati heritage context |
| 75% | 399.92, −751.54 | Eye level | 68° | Street along OSM way 361247974 |
| 100% | Initial framing | Responsive | 47° | Interactive overview |

Pitch, bearing, range, focus and lens share the same state. Distance drives boundary opacity, shadows, markers, atmosphere and detail loading. The heading shifts vertically and changes at scene midpoints. No autoplay timeline or smoothing library runs.

Journey keeps native scrolling. Dragging with a mouse enters Explore. Explore assigns the wheel over the canvas to zoom. Choose Journey to resume the current scroll position. Arrow keys orbit in Explore when page focus is outside a form control. Shift with arrows or drag pans. Fixed eye points allow looking around and lens zoom. Aerial view exits inspection.
