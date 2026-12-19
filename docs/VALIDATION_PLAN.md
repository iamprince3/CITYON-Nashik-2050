# Validation protocol

Run from the repository root in PowerShell after the setup in README.

1. Run `.venv\Scripts\python gis/scripts/validate.py`. Require all emitted outer rings to be valid and contained within boundary rounding tolerance. Test all street cameras against source ways and adjacent polygons. Match tile feature counts including split IDs. Check selected district ordering and numeric projection residuals.
2. Run `npm.cmd --prefix frontend run build`. Separately type-check the scenario interfaces with `frontend\node_modules\.bin\tsc.cmd --noEmit --ignoreConfig --skipLibCheck scenarios/contracts.ts`.
3. Start the server at 127.0.0.1 port 5173. Run `.venv\Scripts\python gis/scripts/browser.py` with Chrome and Playwright ffmpeg installed. This refreshes the evidence directory. The harness verifies wheel scrolling both ways, pose equality, actual drag orbit, Shift-pan, wheel zoom, compass, reset, zoom buttons, inspection, layer state, confidence, navigation and mobile width. Reject browser exceptions or console errors.
4. Compare the ten checkpoint captures in pairs. Check the heritage reference panel for junction, bridge and river placement. Inspect street and mobile frames for clipping. Review browser.json for camera arrays, render counts, ratio and GPU. Decode the saved WebM separately.
5. For municipal acceptance, acquire a licensed dated municipal vector, confirm its status with NMC, compare area, intersection and boundary distances and rebuild the tile inventory. Collect independent same-feature points and survey heights. Report each residual in metres with dates and reference uncertainty. No pass threshold has been authorized.

The present tests exercise selected interactions and source consistency. They do not exhaustively test touch devices, every route between stops or every visible façade.
