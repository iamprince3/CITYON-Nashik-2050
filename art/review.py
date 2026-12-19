from playwright.sync_api import sync_playwright
from pathlib import Path
import time,json
out=Path('evidence/phase03/final')
out.mkdir(exist_ok=True)
args=['--force-high-performance-gpu','--use-angle=d3d11']
url='http://127.0.0.1:5196/'
def start(b,route='?prototype',w=1440,h=900):
 global pg
 pg=b.new_page(accept_downloads=True,viewport={'width':w,'height':h},device_scale_factor=1)
 pg.on('console',lambda m:print(m.text[:2000],flush=True) if m.type=='error' else None)
 pg.on('pageerror',lambda e:print(e,flush=True))
 pg.goto(url+route)
 pg.wait_for_function('window.cityState&&!cityState.busy')
 print(pg.evaluate("""()=>{const gl=document.querySelector('#view canvas').getContext('webgl2');return gl.getParameter(gl.getExtension('WEBGL_debug_renderer_info').UNMASKED_RENDERER_WEBGL)}"""),flush=True)
 return pg
def snap(name,pose=None):
 if pose:pg.evaluate('v=>view(v)',pose)
 pg.wait_for_timeout(450)
 pg.wait_for_function('!cityState.busy')
 pg.screenshot(path=out/(name+'.jpg'),quality=94)
def audit():
 with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',args=args)
    start(b,w=1920,h=1080)
    snap('launch',[-2203,-538,106,.264,.10,52])
    snap('street',[-2216.995,-541.599,0,-.1,-2.035,68])
    snap('tree',[-2296.547,-572.926,0,-.09,-1.94,65])
    snap('approach',[-2204,-529,37,.119,-2.18,60])
    snap('avenue',[-2200,-535,62,.21,-1.35,58])
    snap('approach2',[-2196,-532,0,-.205,-.46,68])
    snap('promenade',[252,-770,31,.09,-.32,54])
    snap('quay',[264,-744,0,-.03,.39,67])
    snap('cross',[250,-763,28,.136,-.32,61])
    snap('walk-bank',[276,-727,0,-.1,.52,68])
    pg.select_option('#light','Sunset',force=True)
    snap('river-gold',[249,-763,27,.078,-.1,61])
    pg.select_option('#light','Night',force=True)
    snap('river-night')
    pg.select_option('#light','Day',force=True)
    snap('detail',[-2191,-542,17,-.19,-.46,64])
    t=pg.evaluate('cityState.traffic');x,z=t['bay']['x'],t['bay']['z']
    print(x,z,t['angle'])
    from math import pi,sin,cos
    a=t['angle']
    print(t.get('bay'),flush=True)
    for name,delta in [('vehicle',.85),('side',0),('rear',-pi/2),('front',pi/2)]:
        d=5.5 if name in ['vehicle','side'] else 4.95
        pg.wait_for_function('([x,z])=>cityState.traffic.sources.every(q=>Math.hypot(q.p.x-x,q.p.z-z)>10)',arg=[x,z])
        snap(name,[x+d*sin(a+delta),z+d*cos(a+delta),0,.174,a+delta,43])
    # Use the application's reduced motion option to freeze the active
    # fleet for multi-angle inspection, keeping the road and people visible.
    pg.emulate_media(reduced_motion='reduce')
    pg.evaluate('view([-2204,-529,37,.097,-2.14,61])')
    pg.wait_for_timeout(200)
    traffic=pg.evaluate('cityState.traffic')
    for model,distance,pitch in [('Crossover',5.75,.12),('Hatch',5.15,.14),('Scooter',3.55,.175),('Bus',10.9,.024)]:
        idx=min((i for i,row in enumerate(traffic['motion']) if row['type']==model),key=lambda i:abs(traffic['motion'][i]['m']-202))
        row=traffic['motion'][idx]
        point=traffic['sources'][idx]['p']
        for suffix,offset in [('quarter',.86),('side',0),('front',pi/2),('rear',-pi/2)]:
            if model=='Bus' and suffix=='quarter':offset=pi-.86
            bearing=row['angle']+offset
            snap(model.lower()+'-'+suffix,[point['x']+distance*sin(bearing),point['z']+distance*cos(bearing),0,pitch,bearing,49])
    pg.emulate_media(reduced_motion='no-preference')
    snap('entrance',[-2191,-542,13,-.19,-.46,62])
    snap('bank',[253,-764,68,.36,-.13,61])
    snap('corner',[387,-764,22,-.14,1.04,63])
    q=t['person'];snap('people',[q['x'],q['z'],7,.13,.17,51])
    snap('facade',[-2170,-531,43,.39,-.47,49])
    snap('aerial',[-2200,-535,185,.63,.21,49])
    snap('low',[-2204,-535,0,-.64,-1.05,66])
    pg.select_option('#light','Sunset',force=True)
    snap('golden',[-2204,-529,45,.13,-2.17,60])
    pg.select_option('#light','Night',force=True)
    snap('night')
    snap('night-street',[-2216.995,-541.599,0,-.1,-2.035,68])
    pg.select_option('#light','Rain',force=True)
    snap('wet-street')
    b.close()
if __name__=='__main__':audit()
