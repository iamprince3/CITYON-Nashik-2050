# Timeline and camera

The default scroll journey opens on a proposal for College Road, visits the mapped Godavari and returns to a conceptual future city. The city-year slider selects four design stages. The first future stage masks the existing building IDs intersecting proposal envelopes. The stages increase height and add features such as roof planting, solar arrays and industrial equipment. The discrete slider selects a stage directly. Scroll interpolates the heights and camera trajectory.

The browser keeps native scroll position. A short smoothing window settles on that position. A cubic curve moves the camera horizontally and a separate lift raises it above intermediate buildings. The lens uses a shortest-angle heading and blends pitch and field of view. Reverse scrolling reproduces the camera transforms. Traffic, walking figures, weather and ripples use their own clocks. Reduced motion selects stops directly. Destination selection uses an approach and descent, with a river overlook on the way to Panchavati. The original journeys are available in the compatibility test view.

Walk uses precomputed paths checked against the footprint index in supported areas. Drive follows the selected College Road lane and allows steering within its envelope. The drone uses ground-relative altitude and checks the study polygon before accepting movement. The landscape outside the study supplies a distant visual backdrop.

Quick view simplifies distant buildings, reduces pixel ratio and suppresses shadows. Nearby street assets remain available. Accessible also skips the arrival flight and freezes continuous effects outside Drive. See [controls](../README.md) and [limitations](KNOWN_LIMITATIONS.md).
