# Engineering validation

Run `node --experimental-strip-types scenarios/validate.mjs` with Node 24 from the root. [Recorded checks](../evidence/phase02/math.json) and [default output](../evidence/phase02/defaults.json) are regenerated.

Eight input profiles exercise all three cases and 576 hourly balances. The suite executed 18,820 numerical equality checks including CSV fields, plus range, ordering, reproducibility and rejection assertions. Maximum observed absolute difference across equality checks was 1.82 × 10⁻¹². The absolute tolerance is 10⁻⁶ in each tested unit. Fourteen invalid configurations were rejected.

Independent references include zero and capped solar, 1,369.5 kW at 25 °C and 1,000 W/m², the wind cubic at 7 m/s, wind discontinuities, the midnight baseline, aggregate accounting, a full 1,200 kWh usable storage swing and SOC reconstructed from the AC powers. Zero storage, absent generation, zero demand, an islanded case, reduced efficiencies and a saturated EV window are included. The first midnight hand check omitted the small Gaussian tails. The corrected analytical reference retains them without relaxing tolerance.

The [browser harness](../gis/scripts/phase02.py) checks charge display against SOC, PV bar height against the square-root mapping and synthetic map allocation against hourly demand. It drives negative input tests, controls, saved scenarios and downloaded results. The browser JSON was checked against the Node run and downloaded CSV numerical fields were compared with JSON. Visual checks sample representative hours. This is software validation. It does not calibrate model parameters against actual Nashik consumption.
