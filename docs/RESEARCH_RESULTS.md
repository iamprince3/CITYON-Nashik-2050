# One-day synthetic district comparison

The default run requests 15,741.10 kWh per case including 1,560 kWh at the EV chargers. Each case supplies the requested energy. Storage ends at its initial energy. Values below come from [exported results](../evidence/phase02/export.json).

| Metric | Baseline | Renewable | Intelligent |
|---|---:|---:|---:|
| Imported kWh | 15,741.10 | 6,942.77 | 4,385.45 |
| Renewable kWh | 0 | 12,491.40 | 12,491.40 |
| Peak import kW | 1,369.26 | 1,003.19 | 485.88 |
| Operating cost ₹ | 125,928.77 | 52,170.88 | 33,431.58 |
| Operational kg CO₂e | 11,176.18 | 4,929.37 | 3,113.67 |
| Storage throughput kWh | 0 | 0 | 2,392.60 |
| Equivalent cycles | 0 | 0 | 1 |
| Curtailed kWh | 0 | 2,007.42 | 149.14 |
| Exported kWh | 0 | 1,685.65 | 826.01 |
| Local renewable absorption % | undefined | 70.44 | 92.19 |
| Unserved kWh | 0 | 0 | 0 |

Managed daytime charging shifts EV load into the solar window. Storage moves remaining surplus into later deficit hours. Case C combines these changes so its effect cannot be attributed to either one in isolation.

## Counterexamples

For the overcast profile B and C both import 8,969.35 kWh and cost ₹71,754.79. Peak imports differ at 1,198.08 and 613.93 kW. Lower peak alone yields no savings with this flat tariff.

With imports capped at 280 kW, unserved energy is 9,021.10, 2,549.48 and 894.99 kWh across A, B and C. Lower bills reflect reduced service. Delivered EV energy is 0, 515.49 and 1,560 kWh respectively. Even C fails to serve every load.

These are deterministic examples, with no prediction for Nashik. A feasibility study needs dated load, tariff, weather and emissions evidence plus capital and degradation costs and multi-day storage reconciliation.
