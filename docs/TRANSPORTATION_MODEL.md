# Transportation model

Each active proposal uses a clipped OSM road centreline up to 420 m long. Vehicles follow a distance coordinate with quadratic bends and left-hand lane offsets. Wider routes can include a bus. Narrow streets use smaller vehicles and scooters. Industrial routes replace some cars with electric logistics vehicles. An additional proposed elevated shuttle runs on the Nashik Road demonstration. It is excluded from road vehicle counts.

For density fraction d and route length L metres, the road vehicle count is min(floor(L/14), round(16d)). Nominal speed is 10/(1+2d²) m/s. Travel time in minutes is L/(60v). Congestion is the speed loss fraction 1−v/10. The indicator excludes dwell and signal delay. Signals use 10.5 seconds of green, 2.5 seconds of amber and 7 seconds of red. A braking envelope considers leader spacing, the stop line and curve speed. Vehicles recirculate at route ends. Turnouts and junction movements remain approximate.

A fixed 1/60 s accumulator accepts up to 0.16 s per animation update. Wheel spin is signed travel divided by wheel radius. Wheel contact heights are sampled at the tyre positions to estimate vehicle pitch and roll. The fore and aft tangents set steering. The metro traverses a dedicated viaduct, with a station stop and end reversals.

College Road follows the 402.515 m section of way 213457979. The parallel mapped way contributes context. The two-way boulevard and median use proposed widths and directions. Drive reserves a single lane for the visitor. The car stays between 14 m and 388.515 m along the path, with lateral offsets from −2.72 to −1.53 m. Its speed ranges from 3.7 m/s in reverse to 10.8 m/s forward. The other lane remains active. Steering, red light assistance and clearance use constraints within that corridor. The automated traffic and driven car use simplified cinematic motion.

Illustrative energy per pass is L/1000 × (1.15 + 0.18 × (n−1)) kWh for a positive vehicle count, otherwise zero. The nominal indicator assumes one bus-equivalent and n−1 light vehicles even when visual substitutions apply. Drive reserves one lane, so the displayed vehicle count can differ from the nominal count used by this proxy. No passenger model, stop optimization, real traffic telemetry or autonomous driving is represented.

The Electric mobility workspace controls animation density separately from the EV charging fleet. The former is a short visual sample. The latter is an editable district energy assumption. Adding both would double count an unspecified population.
