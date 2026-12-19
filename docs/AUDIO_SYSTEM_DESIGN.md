# Spatial audio

[The current implementation](../frontend/src/sound.ts) starts one Web Audio context when the visitor presses Sound. The camera supplies listener position and orientation. Twenty-two inverse-distance panners mix filtered noise and tones. Wind and rain follow the camera. Traffic, the riverbank, birds, rail and machinery use world positions. Six traffic pairs and a separate driven vehicle pair respond to velocity. A stopped motor loses its moving tone. Master volume, environmental volume and mute are separate controls. Hiding the page suspends the context.

[Recording](../art/capture.py) takes a copy of the master mix through a MediaStream destination. The microphone and other applications are excluded. The mix is synthetic and has no imported audio or music. It approximates location and movement without measured acoustic propagation or building occlusion.

## Original design brief

No playback or audio downloads occur in Phase 01. Later phases should create one AudioContext on explicit activation and resume it only from a user gesture. Keep mute and master gain independent from scene changes.

```mermaid
flowchart LR
 A[Licensed buffer pool] --> B[Point emitters]
 A --> C[Area ambience]
 B --> D[Distance panners]
 C --> E[Zone crossfades]
 D --> M[Category gains]
 E --> M
 U[Interface cues] --> G[Master and mute]
 M --> G
 G --> O[Device output]
```

An emitter record needs a source ID, proof of rights, local XYZ or path, loop points, gain ceiling, reference and maximum distance and active epoch. Update listener pose from the rendered camera. Use inverse distance with a smooth far cutoff, limited concurrent voices and zero gain for sources beyond audible range.

Use line samples for river and railway, moving emitters for EVs and public transport, and bounded public-area proxies for industrial machinery and doors. Blend urban beds, birds, wind and rain across overlapping zones. Avoid overlapping copies of the same loop. Keep interface feedback centred and user-adjustable. Suspend on hidden tabs, fade and disconnect nodes on tile eviction, release unused decoded buffers and close the context on teardown. Test first gesture, repeated toggles, mute persistence, slow navigation and source cleanup.
