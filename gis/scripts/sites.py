"""Proposed redevelopment envelopes only, no edits to source geography."""
import json,math
from pathlib import Path
import shapely as s
from shapely.affinity import rotate
root=Path('frontend/public')
d=json.loads((root/'geography/city.json').read_text())
def xy(p):return list(zip(p[::2],p[1::2]))
def poly(p):return s.Polygon(xy(p))
build=s.STRtree([poly(b[0]) for b in d['buildings']])
avoid=s.STRtree([s.LineString(xy(p)).buffer(w/2+1) for p,w,*_ in d['roads']+d['rail']+d['stream']]+[poly(p).buffer(3) for p,t in d['water']+d['green']])
plans=[]
for j,families in enumerate(['hhc','chh','trmoatromlar','rralarmr','iiii','iiii','comc','smosmac']):
 x,z,u,v,key=d['streets'][j]
 if j==4:x,z=-7285,-248
 roads=[(s.LineString(xy(p)),w,i) for p,w,b,i in d['roads'] if w>=5 and not b and any(abs(a-x)<370 and abs(b-z)<370 for a,b in xy(p))]
 roads.sort(key=lambda a:a[0].distance(s.Point(x,z))+max(0,180-a[0].length)*.65-a[1]*6)
 route,w,i=roads[0]
 if j in [2,3]:route,w,i=next(r for r in roads if r[2]==key)
 from shapely.ops import substring
 t=route.project(s.Point(x,z))
 route=substring(route,max(0,t-210),min(route.length,t+210))
 slots=[];hide=set()
 def candidates():
    for g,width,_ in [(route,w,i)]+roads[:25]:
        for n in sorted(range(1,int(g.length),6),key=lambda n:g.interpolate(n).distance(s.Point(x,z))):
            p=g.interpolate(n);q=g.interpolate(n+1)
            angle=math.atan2(q.y-p.y,q.x-p.x)
            for sign in [-1,1]:
                for a,b in ([(44,30),(30,20)] if j in [4,5] else [(26,20),(20,16),(16,14)] if j>=2 else [(13,10)]):
                    offset=sign*(width/2+6+b/2)
                    X=p.x-math.sin(angle)*offset;Z=p.y+math.cos(angle)*offset
                    if math.hypot(X-x,Z-z)>240:continue
                    rect=rotate(s.box(X-a/2,Z-b/2,X+a/2,Z+b/2),angle,use_radians=True)
                    if avoid.query(rect,predicate='intersects').size or any(r.distance(rect)<7 for r in slots):continue
                    ids=build.query(rect.buffer(1),predicate='intersects')
                    if any(d['buildings'][k][3]==3 for k in ids):continue
                    hide.update(d['buildings'][k][-1] for k in ids)
                    slots.append(rect)
                    yield [round(X,3),round(Z,3),round(-angle,5),a,b]
 sites=[[*p,f] for f,p in zip(families,candidates())]
 plans.append(dict(sites=sites,hide=sorted(hide),route=list(route.coords),width=w,way=i))
 print(j,len(sites),sites[:2],round(route.length),len(hide))
(root/'proposals.json').write_text(json.dumps(plans,separators=(',',':')))
