# Performance report

## Phase 03 · Windows production build

Chrome 158 on the Lenovo laptop reported Intel UHD Graphics 0x468B in the default headless probe. The high-performance Direct3D 11 probe and the actual CITYON WebGL2 canvas reported NVIDIA GeForce RTX 3050 6GB Laptop GPU 0x25EC through ANGLE. NVIDIA reported 6,144 MiB and driver 617.71. The launcher requests the latter configuration in a dedicated browser profile. View options shows the adapter from the active context. These tests used headless Chrome. A visible user session can select a different GPU.

| Rendered experience | Time | Rendered updates | Average per second | Median interval | 95th percentile |
|---|---:|---:|---:|---:|---:|
| College Road sidewalk with moving traffic | 21.004 s | 1,009 | 48.04 | 20.8 ms | 21.0 ms |
| Warm forward scroll across the ten stops | 16.000 s | 1,857 | 116.06 | 7.0 ms | 13.9 ms |

Both used a 1,920 × 1,080 browser viewport on High. Adaptive pixel ratio reached 0.8, equivalent to a 1,536 × 864 WebGL buffer. Screenshots retain the full viewport dimensions. The test counts changes in the application render counter on animation frames. It measures application updates, including time spent waiting between updates, without a hardware scan-out measurement. Standing views are rate limited. Scroll continually requests updates. The two tests have different workloads.

First settled view including page creation took 4.97 s. The first Panchavati selection took 8.32 s including setup, the flight and test polling. Subsequent selected-district approaches took around 3.91–3.93 s including the 3.9 s path. The peak final camera pass during the scroll showed 1,956 draws and 5,184,054 triangles. The active river view can use an additional reflection pass. Browser JS heap samples were 171 MB initially, 303 MB at peak and 190 MB at the end of that scroll. The test did not measure total VRAM residency.

Repeated façade parts and vegetation are instanced. Vehicle shells and wheels change mesh detail with distance. Geographic tiles are loaded around the active target and stale responses are discarded. The main road and terrain meshes stay resident. Low and Accessible reduce resolution and long-range detail. Accessible also freezes autonomous motion and skips approach flights. Ultra uses a fixed 1.5 pixel ratio. Cold loading, material compilation and layer changes can still cause hitches. Vite reported a 769.76 kB main script, 215.23 kB gzip, above its 500 kB advisory threshold.

[Production test data](../evidence/phase03/final/checks.json) · [Geographic browser regression](../evidence/phase03/final/browser/browser.json) · [Engineering browser regression](../evidence/phase03/final/phase02/browser.json) · [GPU probe](../art/gpu.py)

## Historical measurements


[Browser output](../evidence/phase01/browser.json) · 15 December 2026

Chrome 158.0.8127.109 in headless mode reported ANGLE Intel UHD Graphics 0x468B, Direct3D 11. No RTX measurements were made.

| Measurement | Observed result |
|---|---|
| Local Vite navigation through first application render | 0.942 s |
| Desktop viewport | 1280 × 800 |
| Continuous scripted scroll | 8.0064 s |
| Completed renderer calls during benchmark | 673 |
| Mean application render rate | 84.06 frames/s |
| End pixel ratio | 0.8 |
| Static geography files | About 14 MB including detail duplicates |
| Production JS | 556.62 kB, 142.04 kB gzip |

The benchmark samples the application's frame counter after renderer.render, excludes checkpoint screenshots and runs after interaction tests with warmed caches. No render is counted for a scroll update alone. This measures submitted frames, not monitor presentation, GPU completion, worst-case latency or sustained laptop performance. The recording is a separate Playwright capture. One sample cannot establish a performance guarantee.

Vite reports a bundle size advisory above 500 kB. The heaviest remaining costs are upfront city geometry, base terrain, detail instance rebuilds and close shadows. Future profiling should track frame-time percentiles and memory on integrated and discrete GPUs before adding scene content.


## Phase 02 · integrated journey

[Chrome test data](../evidence/phase02/browser.json) · [Classic journey regression](../evidence/phase02/regression/browser.json)

Headless Chrome 158.0.8127.109 reported ANGLE Intel UHD Graphics 0x468B, Direct3D 11. Desktop viewport 1366 × 810. First rendered frame 2.101 s. A 10.0045 s warm scroll benchmark counted 754 rendered frame changes, 75.37 per second. Median observed interval 13.7 ms and p95 27.9 ms. Maximum observed draw count 235 and triangles 3,236,989. End pixel ratio 0.8. The separate five-stop regression measured 87.55 application frames/s. Sampling observes completed application renders on animation callbacks. Display refresh and actual GPU retirement were not measured.

Fifteen selector transitions including programmed 1.05 s easing and test polling took 1.077–1.179 s. The three-case numerical run took 0.5 ms in a single timed browser sample. The renderer reported three textures at benchmark end. A 2048² 32-bit surface costs 16 MiB. A same-size colour and depth pair would require about 32 MiB before driver overhead. Actual formats, total VRAM and buffer residency were not measured.

LODs switch at combined focus distance and range of 285, 620 and 1,700 m. Full close façades, intermediate façades, massing with slab bands and distant shells share instanced assets. Quick view uses simplified nearby massing and a 0.65 pixel ratio. Only local traffic animates. Hidden windows suspend rendering. Reduced motion freezes continuous effects. A jump at LOD boundaries remains visible. The final bundled script was 611.09 kB or 162.14 kB gzip. Vite retained its chunk advisory. No RTX result or physical mobile performance claim is available.
