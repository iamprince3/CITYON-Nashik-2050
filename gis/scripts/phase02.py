import json,time,math
from pathlib import Path
from playwright.sync_api import sync_playwright
out=Path('evidence/phase02')
url='http://127.0.0.1:5173'
errors=[]
report={'errors':errors,'transitions':[]}
def start(ctx):
 global pg
 pg=ctx.new_page()
 pg.on('pageerror',lambda e:errors.append(str(e)))
 pg.on('console',lambda m:errors.append(m.text) if m.type=='error' or 'INVALID_OPERATION' in m.text else None)
 t=time.perf_counter()
 pg.goto(url)
 pg.wait_for_function('window.cityState?.frame')
 return time.perf_counter()-t
def state():return pg.evaluate('cityState')
def settle():
 pg.evaluate('()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>r(true))))')
 pg.wait_for_timeout(115)
 pg.wait_for_function('!cityState.busy')
 return state()
def click(k):
 pg.click('#'+k)
 return settle()
def shot(n):
 settle()
 pg.screenshot(path=out/(n+'.png'))
 print(n,flush=True)
def choose(k,value):
 pg.select_option('#'+k,str(value))
 return settle()
def mode(m):return choose('toolsMode',m)
def district(j):
 start=time.perf_counter()
 s=choose('district',j)
 assert s['selected']==j
 report['transitions'].append([j,time.perf_counter()-start,s['draws'],s['triangles']])
def tab(i):
 pg.locator('#workspace').select_option(index=i)
 settle()
 assert len(pg.locator('#analysis').inner_text())>40
def setval(k,v):
 pg.locator('#'+k).evaluate('(e,v)=>{e.value=v;e.dispatchEvent(new Event("input"))}',v)
 return settle()
def scroll(i):
 pg.evaluate('i=>scrollTo(0,(document.documentElement.scrollHeight-innerHeight)*i/9)',i)
 pg.wait_for_function('Math.abs(cityState.progress-'+str(i/9)+')<.001')
 s=settle()
 return [s['pose'],s['position'],s['step']]
with sync_playwright() as p:
 browser=p.chromium.launch(channel='chrome')
 size=dict(width=1366,height=810)
 report['loadSeconds']=start(browser.new_context(viewport=size,accept_downloads=True))
 report['chrome']=browser.version
 report['gpu']=pg.evaluate("""()=>{let gl=document.querySelector('#view canvas').getContext('webgl2');return gl.getParameter(gl.getExtension('WEBGL_debug_renderer_info').UNMASKED_RENDERER_WEBGL)}""")
 shot('01-present')
 assert click('after')['step']==3
 shot('02-future')
 click('showcase')
 shot('04-showcase')
 before=click('swap')
 shot('03-before')
 after=click('swap')
 shot('03-after')
 assert after['position']==before['position'] and before['triangles']!=after['triangles']
 for i in [1,2,3]:assert setval('timeline',i)['step']==i
 for j,n in enumerate(['06-heritage','05-river','08-campus','07-gardens','09-satpur','09-ambad','10-mobility','14-central']):
    district(j);shot(n)
 for j in range(8,13):district(j)
 district(2)
 mode('Walk')
 shot('11-walk')
 pg.evaluate('document.activeElement.blur()')
 a=state()
 pg.keyboard.press('w')
 assert settle()['position']!=a['position']
 click('reset')
 old=mode('Drone')
 pg.evaluate('document.activeElement.blur()')
 pg.keyboard.press('e')
 assert settle()['position'][1]>old['position'][1]
 shot('12-drone')
 mode('Explorer')
 click('plus');click('plus');shot('12-close')
 click('command')
 for i in range(12):tab(i)
 tab(5)
 low=setval('density',15)
 high=setval('density',85)
 assert low['traffic']['count']<high['traffic']['count']
 shot('15-traffic')
 tab(6)
 for w in ['Cloudy','Rain','Haze','Sunset','Sunrise']:
    assert choose('weather',w)['weather']==w
 click('dismiss');shot('13-sunrise')
 click('command');tab(6);choose('weather','Night');click('dismiss');shot('14-night')
 click('command');tab(6);choose('weather','Day')
 click('linked')
 assert setval('hour',1)['weather']=='Night'
 click('linked');setval('hour',12)
 mode('Energy')
 pg.wait_for_function('cityState.engineering!=null')
 verify=state()
 assert abs(verify['engineering']['soc']-verify['h']['soc'])<1e-5
 assert abs(verify['engineering']['flows'][0]-min(42,math.sqrt(verify['h']['pv'])*1.1))<1e-6
 shot('16-energy')
 tab(3);setval('hour',15);shot('17-battery')
 click('dismiss');shot('20-flows')
 demand=mode('Demand map')
 assert abs(sum(demand['engineering']['allocation'])-demand['h']['demand'])<1e-6
 click('dismiss');shot('20-heat')
 district(2)
 mode('X-ray');click('slice');setval('opacity',15);click('net1');shot('18-section')
 mode('Blueprint');click('net1');shot('19-blueprint')
 mode('Simulation')
 shot('21-builder')
 prior=pg.locator('.plot').first.inner_html()
 setval('in-etaC',0)
 assert 'Error' in pg.inner_text('#status')
 setval('in-etaC',.94);setval('in-residential',520);click('run');report['simulationMs']=state()['simulationMs']
 assert pg.locator('.plot').first.inner_html()!=prior
 click('save');click('resetInputs')
 pg.select_option('#example','Saved scenario');click('loadExample')
 assert pg.input_value('#in-residential')=='520'
 pg.select_option('#example','Grid stress');click('loadExample')
 click('compareCases');shot('22-comparison')
 tab(8);click('resetInputs');tab(2);shot('22-generation')
 tab(10)
 for ext in ['json','csv']:
    with pg.expect_download() as pending:click(ext)
    pending.value.save_as(out/('export.'+ext))
 a=json.loads((out/'export.json').read_text())
 reference=json.loads((out/'defaults.json').read_text())
 for r,ref in zip(a['results'],reference['results']):
    for row,expected in zip(r['rows'],ref['rows']):
        assert all(abs(v-expected[k])<1e-6 for k,v in row.items())
 assert len((out/'export.csv').read_text().splitlines())==73
 click('command');shot('23-command');click('dismiss')
 mode('2050 journey')
 report['forward']=[scroll(i) for i in range(10)]
 for i in range(10):scroll(i);shot('25-forward-'+str(i))
 for i in reversed(range(10)):
    assert scroll(i)==report['forward'][i]
    shot('25-reverse-'+str(i))
 report['perf']=pg.evaluate("""()=>new Promise(resolve=>{
 let times=[],start=performance.now(),last=start,f=cityState.frame,draws=[],tris=[]
 function frame(now){
 if(f!==cityState.frame){times.push(now-last);last=now;f=cityState.frame;draws.push(cityState.draws);tris.push(cityState.triangles)}
 const dt=now-start
 if(dt>=10000){
 times.sort((a,b)=>a-b)
 resolve({ms:dt,frames:times.length,fps:times.length*1000/dt,p50:times[Math.floor(times.length*.5)],p95:times[Math.floor(times.length*.95)],maxDraws:Math.max(...draws),maxTriangles:Math.max(...tris),ratio:cityState.ratio,textures:cityState.textureCount});return}
 scrollTo(0,Math.max(0,dt/10000)*(document.documentElement.scrollHeight-innerHeight));requestAnimationFrame(frame)}
 requestAnimationFrame(frame)})""")
 print(report['perf'],errors,flush=True)
 pg.context.close()
 start(browser.new_context(viewport=dict(width=390,height=844),reduced_motion='reduce'))
 click('showcase');mode('Quick view')
 assert state()['ratio']<1
 shot('24-mobile')
 click('command');tab(3);shot('24-mobile-graphs')
 assert pg.evaluate('document.documentElement.scrollWidth===innerWidth')
 pg.context.close()
 (out/'browser.json').write_text(json.dumps(report,indent=2))
 assert not errors,errors
 ctx=browser.new_context(viewport=size,record_video_dir='gis/raw',record_video_size=size)
 start(ctx);video=pg.video
 mode('2050 journey')
 for j in range(1,10):
    pg.evaluate("""i=>new Promise(done=>{
    let t=performance.now(),y=scrollY,d=(document.documentElement.scrollHeight-innerHeight)*i/9-y
    function step(now){let u=Math.max(0,Math.min(1,(now-t)/1900));scrollTo(0,y+u*d);if(u===1)done();else requestAnimationFrame(step)}
    requestAnimationFrame(step)})""",j)
    settle();pg.wait_for_timeout(440)
 ctx.close()
 video.save_as(out/'26-walkthrough.webm');video.delete()
 browser.close()
 assert not errors,errors
 print('PASS')
