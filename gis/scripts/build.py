import json,gzip,utm,numpy as np,shapely as s,collections,math,re
from pathlib import Path
from mapbox_earcut import triangulate_float64
cfg=json.load(open('gis/metadata/extent.json'))
assert cfg['crs']=='EPSG:4326' and cfg['projection']==32643
out=Path('frontend/public/geography')
out.mkdir(parents=True,exist_ok=True)
def save(name,data,root=out):
 (root/(name+'.json')).write_text(json.dumps(data,separators=(',',':'),allow_nan=False))
def project(a):
 x,y=np.array(a).T
 assert (x>72).all() and (x<78).all() and (y>19).all() and (y<21).all()
 e,n,z,_=utm.from_latlon(y,x)
 assert z==43
 return np.stack([e,-n],axis=-1)
origin=project(cfg['origin'])
def local(a):return project(a)-origin
def flat(a):return np.round(np.array(a),2).flatten().tolist()
clip=s.Polygon(local(cfg['ring']))
assert clip.is_valid
s.prepare(clip)
stats=collections.Counter()
stats['areaKm2']=clip.area/1e6
stats['originEN']=[origin[0],-origin[1]]
rows=[json.loads(line) for line in open('gis/raw/local.jsonl',encoding='utf8')]
ways={i:(t,c) for k,i,t,c in rows if k=='w' and len(c)>1}
points={i:c for k,i,t,c in rows if k=='n'}
# Project a single array to avoid different central meridians and per-way overhead.
coords=local([p for t,c in ways.values() for p in c])
idx=0
lines={}
for i,(t,c) in ways.items():
 lines[i]=s.LineString(coords[idx:idx+len(c)])
 idx+=len(c)
places=[]
for name,i in cfg['places'].items():
 p=s.Point(local(points[i])) if i in points else lines[i].interpolate(.5,normalized=True)
 assert clip.contains(p)
 places.append([name,i,*flat(p.coords)])
stats['stationToRldaSiteM']=s.Point(places[6][2:]).distance(s.Point(local([73+50/60+31.67/3600,19+56/60+53.76/3600])))
stats['roundTripMaxM']=0
for _,_,x,z in places:
 lat,lon=utm.to_latlon(x+origin[0],-z-origin[1],43,northern=True)
 stats['roundTripMaxM']=max(stats['roundTripMaxM'],float(np.linalg.norm(local([lon,lat])-[x,z])))
dem={i:np.frombuffer(gzip.open(f'gis/raw/{i}.gz').read(),'>i2').reshape(3601,3601) for i in [19,20]}
X,Z=np.meshgrid(np.arange(-10400,8401,40),np.arange(-5400,7601,40))
lat,lon=utm.to_latlon(X+origin[0],-Z-origin[1],43,northern=True)
H=np.zeros_like(X)
for i,a in dem.items():
 m=np.floor(lat)==i
 H[m]=a[np.rint((i+1-lat[m])*3600).astype(int),np.rint((lon[m]-73)*3600).astype(int)]
assert H.min()>0
for _ in range(3):
 b=np.pad(H,1,mode='edge')
 H=sum(b[i:i+len(H),j:j+H.shape[1]] for i in range(3) for j in range(3))/9
H[~s.contains_xy(clip.buffer(120),X,Z)]=600
data=dict(boundary=flat(clip.exterior.coords),places=places,dem=H.round(1).tolist(),roads=[],rail=[],water=[],green=[],industrial=[],buildings=[],stream=[])
tiles=collections.defaultdict(list)
seen=set()
rivers=[];water=[];roads=[];buildings=[];industry=[]
for i,g in lines.items():
 t,c=ways[i]
 if not clip.intersects(g):continue
 if t.get('landuse')=='industrial' and g.is_ring:industry.append(s.Polygon(g))
zones=s.union_all(industry)
s.prepare(zones)
def addpoly(g,key,t,i):
 if not g.is_valid:
    stats['invalid']+=1
    g=s.make_valid(g)
 for p in s.get_parts(clip.intersection(g)):
    if p.geom_type!='Polygon' or p.area<2:continue
    p=p.simplify(.18 if key=='buildings' else .6)
    if p.is_empty:continue
    hsh=(key,p.normalize().wkb)
    if hsh in seen:
        stats['duplicates']+=1
        continue
    seen.add(hsh)
    xy=np.array(p.exterior.coords)[:-1]
    if not s.Polygon(xy.round(2)).is_valid:
        stats['roundingRepairs']+=1
        p=s.set_precision(p,.01)
        assert p.geom_type=='Polygon' and not p.is_empty
        xy=np.array(p.exterior.coords)[:-1]
    tri=triangulate_float64(xy,np.array([len(xy)],dtype='uint32')).tolist()
    rec=[flat(xy),tri]
    if key=='buildings':
        b=t['building']
        kind=1 if b in ['factory','industrial','warehouse'] or zones.contains(p.centroid) else 2 if b in ['commercial','retail','office','hotel'] else 3 if 'religion' in t or b in ['temple','church','mosque'] else 4 if 'amenity' in t else 0
        def num(k):
            v=t.get(k,'')
            return float(v) if re.fullmatch(r'\d+(\.\d+)?',v) else 0
        h,l=num('height'),num('building:levels')
        method=2 if 2<=h<=200 else 1 if 0<l<=50 else 0
        height=h if method==2 else l*3.2 if method else [6.4 if p.area<180 else 12.8,9,13,8,10][kind]
        stats[['defaultHeight','levelHeight','tagHeight'][method]]+=1
        stats['footprintM2']+=p.area
        stats['type'+str(kind)]+=1
        buildings.append(p)
        rec.extend([round(height,2),kind,method,i])
        x,z=p.centroid.coords[0]
        tiles[f'{math.floor(x/500)}_{math.floor(z/500)}'].append(rec)
    elif key=='water':water.append(p)
    stats[key]+=1
    data[key].append(rec)
for i,g in lines.items():
 if not clip.intersects(g):continue
 t,c=ways[i]
 if g.is_closed and len(c)>3:
    key='buildings' if t.get('building') not in [None,'no','roof'] else 'water' if t.get('natural')=='water' or t.get('waterway')=='riverbank' else 'green' if t.get('leisure') in ['park','garden','pitch'] or t.get('landuse') in ['grass','forest','recreation_ground'] else 'industrial' if t.get('landuse')=='industrial' else ''
    if key:addpoly(s.Polygon(g),key,t,i)
 hw=t.get('highway')
 key='roads' if hw and hw not in ['construction','proposed'] and t.get('area')!='yes' else 'rail' if t.get('railway') in ['rail','platform'] else 'stream' if t.get('waterway')=='river' else ''
 if not key or t.get('tunnel')=='yes':continue
 width={'motorway':12,'trunk':10,'primary':9,'secondary':8,'tertiary':7,'residential':5,'path':2,'steps':2,'footway':2,'service':4}.get(hw,5) if hw else 3 if key=='rail' else 10
 for a in s.get_parts(clip.intersection(g)):
    if a.geom_type!='LineString' or a.length<1:continue
    ident=(key,a.normalize().wkb)
    if ident in seen:
        stats['duplicates']+=1
        continue
    seen.add(ident)
    b=a.simplify(.35)
    stats[key]+=1
    stats[key+'M']+=a.length
    if key=='roads':
        roads.append((i,b,width))
        stats['maxRoadSimplificationM']=max(stats['maxRoadSimplificationM'],a.hausdorff_distance(b))
    if t.get('name')=='Godavari':rivers.append(a)
    data[key].append([flat(b.coords),width,int(t.get('bridge','no')!='no'),i])
for k,i,t,c in rows:
 if k=='r' and (t.get('natural')=='water' or t.get('water')) and c:
    for p in s.get_parts(s.polygonize([lines[j] for j,r in c if j in lines and r=='outer'])):
        if clip.intersects(p):addpoly(p,'water',t,i)
river=s.union_all(rivers)
wet=s.union_all(water)
stats['godavariM']=river.length
stats['godavariOutsideWaterM']=river.difference(wet).length
stats['alternateRamKundToRiverM']=river.distance(s.Point(local(points[3051834900])))
stats['localityToRamtirthApproachM']=s.Point(places[1][2:]).distance(s.Point(local([73.792475,20.008059])))
stats['ramkundToRiverM']=river.distance(s.Point(places[1][2:]))
tree=s.STRtree(buildings)
streets=[]
for name,ref,x,z in places:
 p=s.Point(x,z)
 candidates=[]
 for i,g,w in roads:
    if w<4 or g.distance(p)>450:continue
    for a,b in zip(g.coords,list(g.coords)[1:]):
        line=s.LineString([a,b])
        if line.length<15:continue
        q=line.centroid
        near=tree.query(q.buffer(80),predicate='intersects')
        if not len(near) or tree.query(line.buffer(1.5),predicate='intersects').size or wet.intersects(q):continue
        score=q.distance(p)-min(35,len(near))*2-line.length*.05-(100 if i==ref else 0)
        candidates.append((score,[*flat(q.coords),*flat(b),i]))
 streets.append(min(candidates)[1] if candidates else None)
data['streets']=streets
# Retain unsimplified reference lines for a browser comparison of the heritage core.
refbox=s.box(-380,-1420,950,-120)
s.prepare(refbox)
ref=dict(roads=[],buildings=[],water=[])
for i,g in lines.items():
 if not refbox.intersects(g):continue
 t=ways[i][0]
 key='roads' if t.get('highway') else 'buildings' if t.get('building') else 'water' if t.get('natural')=='water' else None
 if key:ref[key].append(flat(g.coords))
save('reference',ref)
stats['roadWayCount']=len(set(r[0] for r in roads))
stats['buildingWayCount']=len(set(r[-1] for r in data['buildings']))
stats['insideDemRangeM']=[H[s.contains_xy(clip,X,Z)].min(),H[s.contains_xy(clip,X,Z)].max()]
data['tiles']=list(tiles)
for key,items in tiles.items():save(key,items)
save('city',data)
save('metrics',stats,Path('gis/metadata'))
print(stats,places,streets)
