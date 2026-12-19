/** Design contracts only. Scenario geometry uses metres in the CITYON local frame. */
export type Epoch = 2026 | 2030 | 2040 | 2050
export type Evidence = 'VERIFIED' | 'ESTIMATED' | 'CONCEPTUAL'
export interface Overlay {
 id:string
 sourceFeatureIds:string[]
 year:Epoch
 category:'architecture'|'landUse'|'renewable'|'mobility'|'greenSpace'|'retrofit'
 confidence:Evidence
 geometry: {type:'Point'|'LineString'|'Polygon',verticesXYZ:[number,number,number][]}
 heritageReview:string
}
export type Series = {
 values:number[] // 24 finite hourly values indexed 0 through 23 IST
 unit:'kW'|'kWh'|'INR/kWh'|'kgCO2e/kWh'|'fraction'|'boolean'|'m/s'|'W/m2'
 source:string
 method:string
}
export interface Inputs {
 observed:Record<string,Series>
 estimated:Record<string,Series>
 synthetic:Record<string,Series>
 bindings:Record<'solarAC'|'windAC'|'residential'|'commercial'|'industrial'|'ev'|'gridAvailable'|'importPrice'|'exportPrice'|'carbonIntensity',string>
}
export interface Run {
 district:string
 epoch:Epoch
 dateIST:string
 seed:number
 inputDigest:string
 policy:'baseline'|'renewables'|'storage'|'smartCharging'
 inputs:Inputs
 battery:{capacityKWh:number,initialKWh:number,minKWh:number,maxKWh:number,chargeKW:number,dischargeKW:number,etaCharge:number,etaDischarge:number}
 sessions:{arrivalHour:number,departureHour:number,requestedKWh:number,chargerKW:number,efficiency:number}[]
}
export interface Hour {
 h:number
 solarKW:number
 windKW:number
 loadKW:number
 evKW:number
 importKW:number
 exportKW:number
 chargeKW:number
 dischargeKW:number
 curtailedKW:number
 unmetKW:number
 storedKWh:number
 socFraction:number
 netINR:number
 kgCO2e:number
 residualKW:number
}
export interface Result {
 hours:Hour[]
 peakImportKW:number
 peakDemandKW:number
 renewableUtilization:number|null
 missedEVKWh:number
}
