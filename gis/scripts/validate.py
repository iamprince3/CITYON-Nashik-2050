import json,math
from pathlib import Path
import shapely as s
from collections import Counter
import numpy as np
root=Path('frontend/public/geography')
d=json.loads((root/'city.json').read_text())
def xy(p):return np.array(p).reshape(-1,2)
extent=s.Polygon(xy(d['boundary'])).buffer(.03)
s.prepare(extent)
places={n:s.Point(x,z) for n,i,x,z in d['places']}
assert all(extent.contains(p) for p in places.values())
assert places['Satpur MIDC'].x<places['College Road'].x<places['Panchavati'].x<places['Nashik Road'].x
assert places['Ambad industrial area'].y>places['Satpur MIDC'].y
assert places['Nashik Road'].y>places['Dwarka'].y
metrics=json.loads(Path('gis/metadata/metrics.json').read_text())
assert metrics['roundTripMaxM']<.01 and metrics['maxRoadSimplificationM']<=.351
polys=[]
for p,t,h,k,m,i in d['buildings']:
 a=xy(p)
 g=s.Polygon(a)
 assert extent.covers(g) and g.is_valid and h>0 and len(t)%3==0 and max(t)<len(a),i
 polys.append(g)
assert len(polys)==metrics['buildings']
idx=s.STRtree(polys)
for x,z,u,v,i in d['streets']:
 assert not idx.query(s.Point(x,z).buffer(1.4),predicate='intersects').size
 assert min(s.LineString(xy(p)).distance(s.Point(x,z)) for p,w,br,j in d['roads'] if j==i)<.02
for name in ['roads','rail','stream']:
 for p,w,br,i in d[name]:
    assert extent.covers(s.LineString(xy(p))) and w>0,i
assert Counter(b[-1] for b in d['buildings'])==Counter(b[-1] for key in d['tiles'] for b in json.loads((root/(key+'.json')).read_text()))
print('PASS',len(polys),'polygons,',len(d['streets']),'street cameras,',len(d['tiles']),'tiles')
