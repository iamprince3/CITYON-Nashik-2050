const fs=require('fs'), reader=require('osm-pbf-parser')(), pts=new Map()
const out=fs.createWriteStream('gis/raw/local.jsonl')
fs.createReadStream('gis/raw/region.osm.pbf').pipe(reader).on('data',rows=>{
for(const a of rows){
 const t=a.tags||{},id=a.id
 let c
 if(a.type==='node'){
 if(!(a.lon>73.58&&a.lon<74.03&&a.lat>19.8&&a.lat<20.18))continue
 c=[a.lon,a.lat];pts.set(id,c)
 if(!t.name&&!t.place)continue
 }else if(a.type==='way'){
 if(!a.refs.some(r=>pts.has(r)))continue
 c=a.refs.map(r=>pts.get(r)).filter(Boolean)
 }else{
 if(t.boundary&&/nashik|nasik/i.test(JSON.stringify(t)))console.log(id,t.name,t.admin_level)
 if(!t.boundary&&!t.water&&!t.waterway&&t.natural!=='water')continue
 c=a.members.filter(m=>m.type==='way').map(m=>[m.id,m.role])
 }
 const tags=Object.fromEntries(Object.entries(t).filter(([k])=>/^(name|name:en|place|admin_level|boundary|building|height|building:levels|highway|bridge|railway|landuse|waterway|natural|leisure|water|amenity|public_transport|historic|tourism|religion|man_made|tunnel|area)$/.test(k)))
 out.write(JSON.stringify([a.type[0],id,tags,c])+'\n')
}
}).on('end',()=>out.end())
