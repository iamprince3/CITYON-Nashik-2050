# Command Centre manual

Choose **Engineering** at the upper right. Select a workspace in the drawer header. Use the year control to compare the present and proposed city at the same location. Close the drawer with ×. The three case names refer to synthetic district studies.

| Workspace | Operation |
|---|---|
| City overview | Review demand, import and generation. Open virtual flows. |
| Architecture & development | Jump to the showcase. Use the district menu for other anchors. |
| Renewable energy | Edit PV, wind and resource inputs and inspect hourly outputs. |
| Battery storage | Change ratings, efficiencies and bounds. Inspect SOC and dispatch in Intelligent. |
| Demand analysis | Adjust scale, sector kW and efficiency. |
| Electric mobility | Change street density in a nearby future district or change the simulated charging fleet. |
| Environment | Choose lighting, cloud, rain or haze. Link daylight to hour or edit numerical weather explicitly. |
| Sustainability | Compare operational emissions, service, cost and renewable use. |
| Scenario builder | Validate, run, reset, save or load an example. Save overwrites the one local slot. |
| Comparative research | Read the common-input comparison, including unserved loads. |
| Results export | Download all cases as CSV or JSON. |
| Engineering guide | Check the balance equation and storage convention. |

The scenario menu and IST hour control select the displayed case and interval. Visual weather never changes generation calculations. The clock link changes lighting from the selected hour. Rain is a local particle effect. The sun angles are illustrative.

## Technical views

Energy places an elevated diagram above the active anchor. Bar height in scene metres is min(42, 1.1√kW). Flow dots indicate sign convention and direction only. Import, PV, wind, discharge and deficit indicators point toward the virtual bus. Charge, EV service and exports point away. Unmet load is an accounting shortfall. The centre gauge spans 26 m at 100% SOC. Four surrounding pads show sector loads. Roof tint and rotor speed are aggregate visual cues. They do not represent production from particular properties.

Demand map distributes requested demand over eight anchors using fixed synthetic shares by sector in systems.ts. Each column sums to one. Heights scale at 1.8 m/kW and colour saturates at 260 kW. These are symbolic dimensions. The two river anchors are close at overview scale.

X-ray and Blueprint show a local example beneath the focus. Adjust opacity and switch individual layers or clip the southern surface. The symbols move with the inspection focus. They have no connection to operating infrastructure. Use Explore to leave the technical view. On smaller displays close the drawer to regain access to controls underneath it.
