# District energy experiment design

Research question — How could local renewables, storage and managed EV charging reduce grid demand, operating costs and operational emissions while delivering the same services?

This is a contract for Phase 02. There are no operational utility feeds, district demand values or simulated results. [Typed inputs and outputs](../scenarios/contracts.ts) keep observed, estimated and synthetic series separate. Bind each input by namespace and key. Archive the source, units, date, method, digest and deterministic seed.

## Reproducible experiment

1. Define one virtual district, 24 consecutive one-hour intervals from midnight IST and 25 storage boundary states. Reject nonfinite values, wrong units, negative physical demands and invalid efficiencies. Use a documented weather year and AC generation profiles. PV inputs include irradiance, orientation, temperature, losses and inverter clipping. Wind uses a hub-height series and manufacturer power curve with cut-in and cut-out bounds.
2. Aggregate separate residential, commercial and industrial load schedules. Require a documented sample or clearly synthetic archetype. The mapped footprint alone cannot determine electricity use. Compare baseline, renewables, storage and managed charging using identical weather and service requirements.
3. Represent each charging session by arrival, exclusive departure, delivered energy target, charger limit and efficiency. Baseline charges on arrival. Managed charging ranks eligible hours by surplus then price, with stable hour tie-breaks and a latest-feasible check. Log missed kWh. Never count undelivered energy as savings.
4. Serve demand with generation first. Charge from remaining surplus within power and headroom limits. Discharge only against deficits within reserve and inverter limits. Use the virtual grid for residual demand or export when available. Log curtailment and unmet load during outages. Require equivalent terminal storage for comparative claims.
5. Store hourly results and daily aggregates with the input digest. Rerunning identical inputs must reproduce each trace. No physical network topology is required.

## Accounting

All powers are nonnegative AC kW, Δt = 1 h. Let L include all three sectors and AC EV charging. C and D are battery charge and discharge. E is stored kWh. G is PV plus wind. I and X denote grid import and export.

* E[h+1] = E[h] + (ηc C − D/ηd) Δt. SOC = E / capacity. Disable storage when capacity is zero. Enforce minimum and maximum energy, C × D = 0 and I × X = 0.
* Residual = G + I + D + unmet − L − C − X − curtailed. Require absolute residual below 10⁻⁶ kW and independently reconcile daily storage losses.
* Net variable cost in INR = sum((I × import price − X × export price) Δt). Report demand charges separately only with a documented billing interval. Peak demand = max L. Peak grid draw = max I.
* Operational kg CO₂e = sum(I × interval grid factor × Δt). No export offsets or lifecycle claims. Renewable utilization = sum(G − curtailed − X) / sum(G) for surplus-only charging and no battery exports. Return null for zero generation. This measures local absorption including storage losses.
* Validate zero demand, zero sun, full and empty battery, disconnected grid, infeasible EV deadline, flat tariffs, and repeated seeds. Compare daily import, cost, emissions, peak and unmet service jointly.

The [NREL district modeling review](https://docs.nrel.gov/docs/fy20osti/75478.pdf#page=31) informs aggregation of individual buildings. [System Advisor Model guidance](https://sam.nrel.gov/images/web_page_files/sam-help-2021-12-02.pdf) informs hourly PV and storage accounting. Local tariffs, emissions factors and weather require dated evidence before use.
