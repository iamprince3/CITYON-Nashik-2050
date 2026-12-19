# Synthetic district energy models

The independent [TypeScript engine](../frontend/src/energy.ts) uses 24 one-hour AC intervals from 00 to 23 IST. Values are synthetic examples. The numerical engine imports no scene, network or time APIs. The earlier [research design](ENERGY_SIMULATION_DESIGN.md) records modeling references.

## Resource and load equations

* Plane irradiance G = peak × max(0, sin(π(h−6)/12)) W/m². PV AC kW = nameplate × clamp(G/1000 × PR × (1−0.004(Tcell−25)), 0, 1). Defaults 1,650 kW, 950 W/m², 0.83 and 38 °C.
* Wind v = mean × (1+0.27 cos(π(h−17)/12)) m/s. Default mean 7 m/s and 480 kW nameplate. Power is zero below 3 or at and above 25 m/s. Between cut-in and rated 11 m/s interpolate by (v³−cutIn³)/(rated³−cutIn³). Output stays rated until cut-out. No measured wind series.
* Residential shape is 0.31 + 0.43 exp(−((h−8)/2)²) + 0.75 exp(−((h−20)/3)²). Commercial shape is 1 during [9,19) and 0.19 otherwise. Industry is 1 during [6,22) and 0.62 otherwise. Civic is 0.55 during [6,18) and 1 otherwise. Nominal kW are 300, 340, 275 and 90. The demand multiplier applies to all four. Default 10% building efficiency reduction excludes civic and EV load.
* The fleet comprises 120 identical virtual EVs, 13 kWh AC each, 7 kW each, connected [07,22). Baseline and renewable cases fill earliest hours. Intelligent charging finds a common residual-load level by 80 bisections, clipping hourly EV power to fleet capacity. The window cannot span midnight. The model rejects impossible schedules. Energy is requested at the charger input. Shortage is assigned to EVs first and actual service is recorded separately.

## Dispatch and accounting

PV and wind serve load first. BESS charges only from surplus and discharges only into deficits. C = min(surplus, charge rating, (Emax−E)/ηc). D = min(deficit, discharge rating, (E−Emin)ηd). Both are nonnegative. E′ = E + ηc C Δt − D Δt / ηd. Default 1,500 kWh, 380/400 kW, ηc 0.94, ηd 0.93, SOC 10–90% starting at 10%. No degradation or standby loss.

After dispatch, import up to 1,600 kW or export up to 230 kW. Excess becomes unmet demand or curtailment. Grid + PV + wind + discharge = served + charge + export + curtailed. Hourly power in kW sums numerically to daily energy in kWh with Δt = 1 h.

Cost = import × ₹8 − export × ₹2 per kWh. Operational emissions = import × 0.71 kg CO₂e/kWh. These are hypothetical factors. Capital, demand charges, tax, embodied carbon and export offsets are excluded. Peak import is the highest hourly average. Renewable absorption includes storage losses and excludes exports and curtailment. It is undefined without generation. AC throughput sums charge plus discharge energy. Equivalent cycles divide internal energy movement by twice usable capacity. Terminal energy is reported, not forced. Unequal end states or service invalidate simple savings claims.
