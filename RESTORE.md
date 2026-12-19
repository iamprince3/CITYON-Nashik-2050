# Restoring from GitHub

This private backup deliberately includes the original frontend and its required runtime assets, the Node lockfiles, engineering scenario code, reports and GIS rebuild scripts and attribution. It excludes generated builds, dependencies, browser recordings, temporary evidence and raw GIS/download caches. Therefore the site can be rebuilt from the included derived assets, but byte-exact reprocessing of the older GIS snapshot also requires the pinned original raw inputs discussed in README.md. Links to excluded local videos are not part of this backup.

Run npm.cmd --prefix frontend ci and npm.cmd --prefix frontend run build. Then use Launch-CITYON.cmd or the documented loopback development command. Keep OpenStreetMap and other source attribution intact. This private backup is not a public deployment.
