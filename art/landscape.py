from shapely import Point,LineString,Polygon,STRtree,box
from shapely.affinity import rotate
from pathlib import Path
import json,random,math
r=Path('frontend/public')
d=json.loads((r/'geography/city.json').read_text())
p=json.loads((r/'proposals.json').read_text())
def xy(a):return list(zip(a[::2],a[1::2]))
build=[Polygon(xy(a[0])) for a in d['buildings']]
for plan in p:
 for x,z,a,w,b,_ in plan['sites']:
    build.append(rotate(box(x-w/2,z-b/2,x+w/2,z+b/2),-a,use_radians=True))
walls=STRtree(build)
avoid=STRtree(build+[Polygon(xy(a[0])) for a in d['water']]+[LineString(xy(a)).buffer(w/2+1) for a,w,*_ in d['roads']+d['rail']+d['stream']]+[LineString(q['route']).buffer(q['width']/2+5) for q in p])
random.seed(50)
out=[]
for i,(name,_,x,z) in enumerate(d['places']):
 trees=[]
 # Sample small groves with a minimum spacing and preserve the Ramkund walkway.
 cells=set()
 for _ in range(1100):
    a=x+random.uniform(-300,300);b=z+random.uniform(-300,300)
    for j in range(3 if random.random()<.52 else 1):
        xx=a+random.uniform(-10,10);zz=b+random.uniform(-10,10)
        key=math.floor(xx/6),math.floor(zz/6)
        if key in cells:continue
        if -866<zz<-694 and abs(xx-266-max(0,zz+790)*.175)<7:continue
        if abs(zz+761)<4 and 226<xx<275:continue
        if avoid.query(Point(xx,zz),predicate='dwithin',distance=2.4).size:continue
        cells.add(key)
        trees.append([round(xx,2),round(zz,2),round(random.uniform(3.5,10.8),1)])
 path=[]
 if i<len(p):
    line=LineString(p[i]['route'])
    for sign in [-1,1]:
        q=[]
        for j in range(3,int(line.length)-3):
            u,v=line.interpolate(j),line.interpolate(j+1)
            t=math.atan2(v.y-u.y,v.x-u.x);off=sign*(p[i]['width']/2+.93)
            s=Point(u.x-math.sin(t)*off,u.y+math.cos(t)*off)
            if walls.query(s.buffer(.48),predicate='intersects').size or (q and s.distance(Point(q[-1]))>1.45):q=[];continue
            q.append([round(s.x,3),round(s.y,3)])
            if len(q)>len(path):path=q
 else:
    a,b,u,v,_=d['streets'][i]
    path=[[a+(u-a)*j/12,b+(v-b)*j/12] for j in range(-10,11)]
 # On the Godavari take visitors along the proposed promenade next to the water.
 if i==1:
    path=[[round(265.2+max(0,z+790)*.175,3),z] for z in range(-746,-708)]
    assert not any(walls.query(Point(s).buffer(.48),predicate='intersects').size for s in path)
 print(i,len(path),len(trees))
 out.append(dict(trees=trees,path=path))
(r/'art/land.json').write_text(json.dumps(out,separators=(',',':')))
