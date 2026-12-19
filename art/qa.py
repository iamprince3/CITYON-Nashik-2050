import review as r,json,time
from pathlib import Path
from playwright.sync_api import sync_playwright
out=r.out
errors=[]
with sync_playwright() as p:
 b=p.chromium.launch(channel='chrome',args=r.args,downloads_path=str(Path('gis/raw').resolve()))
 t=time.perf_counter()
 pg=r.start(b,'',1920,1080)
 report={'load':time.perf_counter()-t,'errors':errors,'transitions':[]}
 pg.on('pageerror',lambda e:errors.append(str(e)))
 pg.on('console',lambda m:errors.append(m.text[:200]) if m.type=='error' else None)
 report['gpu']=pg.evaluate("""()=>{const gl=document.querySelector('#view canvas').getContext('webgl2');return gl.getParameter(gl.getExtension('WEBGL_debug_renderer_info').UNMASKED_RENDERER_WEBGL)}""")
 def state():return pg.evaluate('cityState')
 def settle():
    pg.wait_for_timeout(300);pg.wait_for_function('!cityState.busy')
 def shot(n):r.snap(n);print(n,flush=True)
 def choose(i):
    t=time.perf_counter()
    pg.select_option('#district',str(i));settle()
    report['transitions'].append([i,time.perf_counter()-t,state()['geometryCount'],state()['textureCount']])
 def mode(m):
    pg.select_option('#toolsMode',m);settle()
 def key(k):
    start=state()['position']
    pg.evaluate('document.activeElement.blur()')
    pg.keyboard.down(k);pg.wait_for_timeout(750);pg.keyboard.up(k);settle()
    assert state()['position']!=start
 pg.wait_for_timeout(3000);shot('opening')
 pg.click('#sound');pg.wait_for_function('window.soundBus?.active')
 report['sound']=pg.evaluate('soundBus.getAudioTracks()[0].readyState')
 pg.click('#sound');pg.click('#sound')
 for seq in [range(10),range(9,-1,-1)]:
    poses=[]
    for i in seq:
        pg.evaluate('i=>scrollTo(0,(document.documentElement.scrollHeight-innerHeight)*i/9)',i)
        pg.wait_for_function('Math.abs(cityState.progress-'+str(i/9)+')<.001');pg.wait_for_timeout(290)
        settle();s=state();poses.append([s['pose'],s['position'],s['step']])
        if i==1:shot('present-river')
    if seq.step==1:report['forward']=poses
    else:assert report['forward']==poses[::-1]
 for i,n in enumerate(['panchavati','river','college','gangapur','satpur','ambad','station','centre']):
    choose(i);shot(n)
 choose(1);mode('Walk');key('w');shot('river-walk')
 choose(-1);shot('overview')
 choose(2)
 shot('after')
 pg.click('#before');shot('before')
 pg.click('#after');settle()
 mode('Walk');key('w');shot('walking')
 report['walk']=state()['position']
 # Observe a complete red/green traffic cycle on a live sidewalk.
 report['street']=pg.evaluate('''()=>new Promise(resolve=>{
    const start=performance.now(), timings=[], baseline=cityState.traffic
    let previous=baseline, frame=cityState.frame, last=start, stopped=0, drift=0, steering=0, residual=0, slope=0, laneErrors=0, maximum=0
    function sample(now){
        const s=cityState, traffic=s.traffic
        if(s.frame!==frame){
            timings.push(now-last);last=now;frame=s.frame
            maximum=Math.max(maximum,s.draws)
            traffic.motion.forEach((m,i)=>{
                const old=previous.motion[i]
                steering=Math.max(steering,Math.abs(m.steer))
                slope=Math.max(slope,Math.abs(m.slope))
                if(m.sign*m.offset>=0)laneErrors++
                residual=Math.max(residual,Math.abs(m.travel-old.travel+(m.roll-old.roll)*m.radius))
                if(m.speed===0&&old.speed===0&&traffic.red){
                    stopped++
                    drift=Math.max(drift,Math.abs(m.m-old.m),Math.abs(m.roll-old.roll))
                }
            })
            previous=traffic
        }
        if(traffic.time-baseline.time<21){requestAnimationFrame(sample);return}
        timings.sort((a,b)=>a-b)
        resolve({ms:now-start,frames:timings.length,fps:timings.length*1000/(now-start),p50:timings[Math.floor(.5*timings.length)],p95:timings[Math.floor(.95*timings.length)],maximum,ratio:s.ratio,stopped,drift,steering,residual,slope,laneErrors,length:traffic.length})
    }
    requestAnimationFrame(sample)
 })''')
 print('Observed',report['street'],flush=True)
 st=report['street']
 assert st['stopped'] and st['drift']<1e-6 and st['steering']>.001 and st['laneErrors']==0 and st['residual']<1e-5
 mode('Vehicle view');shot('inspection')
 pg.mouse.move(460,550);pg.mouse.down();pg.mouse.move(630,550,steps=10);pg.mouse.up()
 shot('inspection-side')
 mode('Drive')
 pg.wait_for_function('cityState.traffic?.driver')
 initial=state()['traffic']['driver']
 key('w')
 pg.keyboard.down('w');pg.keyboard.down('a');pg.wait_for_timeout(700);pg.keyboard.up('a')
 shot('driving')
 forward=state()['traffic']['driver']
 pg.keyboard.press('c');pg.wait_for_timeout(740);pg.keyboard.up('w')
 shot('chase')
 pg.keyboard.press('r');settle()
 reset=state()['traffic']['driver']
 key('s')
 back=state()['traffic']['driver']
 report['drive']=[initial,forward,reset,back]
 assert initial['m']<forward['m'] and back['m']<initial['m'] and abs(reset['m']-initial['m'])<.01
 pg.keyboard.press('Escape');settle()
 mode('Drone');key('w');key('e');shot('drone')
 mode('Explorer');pg.click('#options')
 for k in ['Sunrise','Cloudy','Rain']:
    pg.select_option('#light',k);pg.click('#options');shot(k.lower());pg.click('#options')
 pg.click('#options')
 pg.click('#command');pg.select_option('#workspace',index=2);shot('engineering')
 pg.select_option('#workspace',index=10)
 for ext in ['csv','json']:
    with pg.expect_download() as dl:pg.click('#'+ext)
    path=out/('study.'+ext)
    dl.value.save_as(path)
    assert path.read_bytes()==Path('evidence/phase02/export.'+ext).read_bytes()
 pg.click('#dismiss')
 pg.click('#options');pg.select_option('#light','Day');pg.click('#options')
 mode('2050 journey');settle()
 report['perf']=pg.evaluate("""()=>new Promise(resolve=>{
 const t=performance.now(),n=cityState.frame,samples=[],mem=[],calls=[],tris=[]
 let last=t,f=n
 function step(now){
 const dt=now-t
 if(f!==cityState.frame){samples.push(now-last);last=now;f=cityState.frame;calls.push(cityState.draws);tris.push(cityState.triangles);mem.push(performance.memory?.usedJSHeapSize)}
 if(dt>=16000){
 samples.sort((a,b)=>a-b)
 resolve({frames:f-n,ms:dt,fps:(f-n)*1000/dt,p50:samples[Math.floor(samples.length*.5)],p95:samples[Math.floor(samples.length*.95)],draws:Math.max(...calls),triangles:Math.max(...tris),ratio:cityState.ratio,heap:[mem[0],Math.max(...mem),mem.at(-1)]});return}
 scrollTo(0,Math.max(0,dt/16000)*(document.documentElement.scrollHeight-innerHeight));requestAnimationFrame(step)}
 requestAnimationFrame(step)})""")
 print(report['perf'])
 pg.close()
 pg=r.start(b,'',390,844)
 pg.emulate_media(reduced_motion='reduce')
 pg.click('#options');pg.select_option('#quality','Accessible');pg.click('#options');choose(2)
 shot('mobile')
 b.close()
 (out/'checks.json').write_text(json.dumps(report,indent=2))
 assert not errors,errors
 print('PASS')
