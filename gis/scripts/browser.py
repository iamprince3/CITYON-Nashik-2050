from playwright.sync_api import sync_playwright
from pathlib import Path
import json,time
import os
out=Path(os.getenv('CITYON_EVIDENCE','evidence/phase01'))
out.mkdir(parents=True,exist_ok=True)
url='http://127.0.0.1:5173'
errors=[]
results={'errors':errors}
def open_view(context):
 global page
 page=context.new_page()
 page.on('pageerror',lambda e:errors.append(str(e)))
 page.on('console',lambda m:errors.append(m.text) if m.type=='error' or 'INVALID_OPERATION' in m.text else None)
 start=time.monotonic()
 page.goto(url)
 page.wait_for_function('window.cityState?.frame')
 return time.monotonic()-start
def state():return page.evaluate('cityState')
def settle():
 page.wait_for_timeout(180)
 page.wait_for_function('!cityState.busy')
 return state()
def shot(n):
 settle()
 page.screenshot(path=out/(n+'.png'))
def scroll(n):
 page.evaluate('n=>scrollTo(0,n*(document.documentElement.scrollHeight-innerHeight)/100)',n)
 page.wait_for_function(f'Math.abs(cityState.progress-{n/100})<.0001')
 return settle()
def click(k):
 page.click('#'+k)
 return settle()
def choose(i):
 page.select_option('#district',str(i))
 assert settle()['selected']==i
def drag(pan=False):
 page.mouse.move(660,420)
 if pan:page.keyboard.down('Shift')
 page.mouse.down()
 page.mouse.move(780,445,steps=6)
 page.mouse.up()
 if pan:page.keyboard.up('Shift')
 return settle()['pose']
with sync_playwright() as p:
 b=p.chromium.launch(channel='chrome')
 viewport=dict(width=1280,height=800)
 results['chrome']=b.version
 results['firstFrameSeconds']=open_view(b.new_context(viewport=viewport))
 results['gpu']=page.evaluate("""()=>{let gl=document.querySelector('#view canvas').getContext('webgl2'),e=gl.getExtension('WEBGL_debug_renderer_info');return e?gl.getParameter(e.UNMASKED_RENDERER_WEBGL):'unknown'}""")
 print(results,flush=True)
 shot('01-study-extent')
 page.mouse.move(700,420)
 page.mouse.wheel(0,400)
 page.wait_for_function('cityState.progress>0')
 page.mouse.wheel(0,-400)
 page.wait_for_function('cityState.progress===0')
 for key,seq in [('forward',range(0,101,25)),('reverse',range(100,-1,-25))]:
    results[key]={}
    for n in seq:
        s=scroll(n)
        results[key][n]=s
        shot('15-'+key+'-'+str(n))
        assert s['pose']==results['forward'][n]['pose'] and s['position']==results['forward'][n]['position']
 assert len(set(tuple(s['pose']) for s in results['forward'].values()))==4
 scroll(25);shot('04-godavari')
 scroll(50);shot('05-panchavati')
 click('free')
 pre=state()['pose']
 orbit=drag()
 pan=drag(True)
 assert pre[4]!=orbit[4] and orbit[:2]!=pan[:2]
 page.mouse.wheel(0,-220)
 assert settle()['pose'][2]<pan[2]
 assert click('north')['pose'][4]==0
 assert click('reset')['pose']==pre
 assert click('plus')['pose'][2]<pre[2]
 assert click('minus')['pose'][2]>pre[2]*.9
 click('street');assert state()['walking']
 shot('10-street')
 click('street')
 click('layers');shot('09-layers')
 checks=page.locator('#checks input')
 assert checks.count()==8
 for j in range(8):
    checks.nth(j).click()
    assert not settle()['visible'][j]
    checks.nth(j).click()
    assert settle()['visible'][j]
 assert click('confidence')['confidence']
 shot('11-confidence')
 click('confidence')
 click('compare')
 page.wait_for_selector('.comparing')
 shot('12-reference')
 click('close')
 for i,n in [(1,'05-ramkund'),(2,'06-college'),(3,'06-gangapur'),(4,'07-satpur'),(5,'07-ambad'),(6,'08-rail'),(8,'13-desktop')]:
    choose(i);shot(n)
 click('home');assert state()['selected']==-1
 shot('02-aerial')
 click('layers')
 for j in [0,2,3,4,5,6]:checks.nth(j).click()
 click('layers');shot('03-roads')
 for j in [0,2,3,4,5,6]:checks.nth(j).evaluate('e=>e.click()')
 page.set_viewport_size(dict(width=390,height=844))
 choose(2);shot('14-mobile')
 click('layers');shot('14-mobile-layers');click('layers')
 click('home')
 assert page.evaluate('document.documentElement.scrollWidth===innerWidth')
 page.set_viewport_size(viewport)
 click('tour')
 scroll(0)
 results['benchmark']=page.evaluate("""()=>new Promise(done=>{
 const t=performance.now(),start=cityState.frame,span=document.documentElement.scrollHeight-innerHeight;
 function run(now){
 const elapsed=now-t;
 if(elapsed>=8000){done({elapsedMs:elapsed,rendered:cityState.frame-start,fps:1000*(cityState.frame-start)/elapsed,ratio:cityState.ratio});return}
 scrollTo(0,span*elapsed/8000);requestAnimationFrame(run)}
 requestAnimationFrame(run)})""")
 print(results['benchmark'],errors,flush=True)
 page.context.close()
 ctx=b.new_context(viewport=viewport,record_video_dir='gis/raw',record_video_size=viewport)
 open_view(ctx)
 video=page.video
 page.wait_for_timeout(900)
 for n in [25,50,75,100]:
    page.evaluate("""end=>new Promise(resolve=>{
    const start=scrollY,delta=(document.documentElement.scrollHeight-innerHeight)*end/100-start,t=performance.now()
    function run(now){const u=Math.max(0,Math.min(1,(now-t)/3000));scrollTo(0,start+delta*u);if(u===1)resolve();else requestAnimationFrame(run)}
    requestAnimationFrame(run)})""",n)
    settle()
    page.wait_for_timeout(700)
 ctx.close()
 video.save_as(out/'16-journey.webm')
 video.delete()
 b.close()
 (out/'browser.json').write_text(json.dumps(results,indent=2))
 assert not errors,errors
 print('PASS')
