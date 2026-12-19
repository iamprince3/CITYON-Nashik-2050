import assert from 'node:assert/strict'
import {writeFileSync,mkdirSync} from 'node:fs'
import {defaults as p,run,solar,wind,csv} from '../frontend/src/energy.ts'
const tol=1e-6
let checks=0,maxError=0
function eq(a,b){
 const err=Math.abs(a-b)
 assert.ok(err<=tol,a+' vs '+b)
 maxError=Math.max(maxError,err);checks++
}
eq(solar(p,-10),0);eq(solar({...p,cellC:25},1000),1369.5)
eq(solar(p,2000),1650);eq(solar(p,0),0)
for(const [speed,expected] of [[0,0],[3,0],[7,480*316/1304],[11,480],[24,480],[25,0],[26,0]])eq(wind(p,speed),expected)
const examples=[p,{...p,irradiance:370},{...p,grid:280},{...p,grid:0,exportLimit:0},{...p,capacity:0,wind:0,solar:0},{...p,etaC:.5,etaD:.8,initial:80},{...p,scale:0,vehicles:0},{...p,vehicles:2,start:4,end:6,daily:14}]
const out=examples.map(q=>{
 const study=run(q)
 assert.deepEqual(study,run({...q}))
 const table=csv(study).split('\r\n').map(line=>line.split(','))
 assert.equal(table.length,73)
 for(const [j,r] of study.results.entries()){
 let e=j===2?q.initial*q.capacity/100:0
 let totalEV=0,totalCost=0,emissions=0
 for(const a of r.rows){
 eq(a.grid+a.pv+a.wind+a.discharge+a.unmet,a.demand+a.charge+a.sold+a.curtailed)
 eq(a.served+a.unmet,a.demand)
 eq(a.charge*a.discharge,0);eq(a.sold*a.grid,0)
 assert(a.charge>=0&&a.charge<=q.chargeLimit&&a.discharge>=0&&a.discharge<=q.dischargeLimit)
 e+=a.charge*q.etaC-a.discharge/q.etaD
 eq(a.stored,e)
 if(j===2&&q.capacity>0){
 eq(a.soc,e*100/q.capacity)
 assert(a.soc>=q.minSOC-tol&&a.soc<=q.maxSOC+tol)
 }else eq(e,0)
 assert(a.grid>=0&&a.grid<=q.grid&&a.sold>=0&&a.sold<=q.exportLimit)
 assert(a.pv>=0&&a.pv<=q.solar&&a.wind>=0&&a.wind<=q.wind)
 assert(a.ev>=0&&a.ev<=q.charger*q.vehicles+tol)
 if(a.h<q.start||a.h>=q.end)eq(a.ev,0)
 totalEV+=a.ev
 totalCost+=a.grid*q.tariff-a.sold*q.credit
 emissions+=a.grid*q.carbon
 const line=table[1+j*24+a.h]
 assert.equal(line[0],r.name)
 for(const [k,v] of Object.entries(a))eq(Number(line[table[0].indexOf(k)]),v)
 }
 eq(totalEV,q.vehicles*q.daily);eq(totalCost,r.summary.cost);eq(emissions,r.summary.co2)
 eq(r.summary.demand,study.results[0].summary.demand)
 eq(r.summary.peak,Math.max(...r.rows.map(a=>a.grid)))
 }
 return study
})
eq(out[0].results[0].rows[0].grid,300*.9*(.31+.43*Math.exp(-16)+.75*Math.exp(-400/9))+340*.9*.19+275*.9*.62+90)
eq(out[0].results[2].summary.throughput,1200/.94+1200*.93)
assert(out[3].results[2].summary.unmet>0)
const invalid=[{scale:-1},{etaC:0},{etaD:1.1},{initial:91},{minSOC:11},{vehicles:.5},{start:22},{end:25},{pr:NaN},{daily:110},{cutOut:11},{rated:3},{grid:Infinity},{capacity:-1}]
for(const patch of invalid)assert.throws(()=>run({...p,...patch}))
mkdirSync('evidence/phase02',{recursive:true})
const report={checks,maxError,tol,invalid:invalid.length,profiles:examples.length,summary:out.slice(0,3).map(a=>a.results.map(r=>r.summary))}
writeFileSync('evidence/phase02/math.json',JSON.stringify(report,null,2))
writeFileSync('evidence/phase02/defaults.json',JSON.stringify(out[0],null,2))
console.log('PASS',checks,maxError)
