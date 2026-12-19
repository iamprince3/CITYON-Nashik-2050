# Coordinate systems

Input axes are longitude, latitude in decimal degrees. The local study area falls within 72–78° E in the northern hemisphere. WGS84 / UTM zone 43N (EPSG 32643) keeps one metre-based projection across both banks. The program checks axis ranges, zone, CRS identifiers and origin before rendering.

Origin at 73.79° E, 20° N projects to E 373420.417671 m and N 2211938.494081 m. Three.js uses x = E − E₀, z = N₀ − N and y = elevation − 600 m. Grid north points along negative z. UTM grid distance approximates ground distance. The scale shows perspective at target depth, or at 10 m for eye views.

DEM values remain relative to the provider datum. The 600 m offset is numerical centring. The display samples nearest posts on a 40 m grid then applies three 3×3 means. The terrain interpolator uses bilinear samples, while the GPU draws two triangles per grid cell. Minor road penetration is possible. Building heights are metres above local ground, independent of DEM values.
