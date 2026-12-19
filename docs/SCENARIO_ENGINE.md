# Scenario engine

[energy.ts](../frontend/src/energy.ts) exposes validate, solar, wind, simulate, run and csv. Use Node with TypeScript stripping or the browser. No Python server is involved. All profiles are synthetic. No measured series is populated. Earlier scenario contracts describe a broader data exchange design. The active implementation uses one flat typed Inputs object, 24 hourly rows and a summary per case. The common assumptions and deterministic profiles are stored with exports.

| Case | Generation | Storage | Charging |
|---|---|---|---|
| Baseline | Virtual grid | Disabled | Earliest available |
| Renewable | PV, wind and grid | Disabled | Earliest available |
| Intelligent | PV, wind and grid | Surplus and deficit dispatch | Net load valley filling |

The same requested loads, resource series, tariffs, availability and charging window apply across a run. No case changes building efficiency implicitly. Future geometry and simulation case are independent. A year selects an urban design, never an automatic electricity forecast.

Input edits recalculate all three cases. Missing or nonfinite inputs, negative values, infeasible windows, noninteger fleet and hours, invalid efficiency and SOC ranges and unordered wind speeds are rejected. The previous valid result remains visible. The saved scenario is one localStorage slot per browser origin. Save requires valid inputs. Default district restores the engine defaults. Overcast reduces peak irradiance to 370 W/m². Grid stress caps import at 280 kW.

JSON contains inputs, results, hourly rows and summaries. CSV contains scenario name, 24 rows per case and repeated input columns. Hour h is the inclusive interval start. Field grid is import, sold is export, stored is end energy and residual is AC power mismatch. Full precision is retained in both files. Display rounding is independent.
