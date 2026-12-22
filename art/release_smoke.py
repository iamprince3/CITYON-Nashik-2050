import json,time,subprocess,pathlib
from playwright.sync_api import sync_playwright
root=pathlib.Path.cwd()
out=root/'evidence'/'city-release'
out.mkdir(parents=True,exist_ok=True)
server=subprocess.Popen(['cmd.exe','/c','npm.cmd','--prefix','frontend','exec','vite','preview','--','--host','127.0.0.1','--port','5297','--strictPort'],cwd=root,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
# npm --prefix exec may resolve cwd incorrectly; invoke the local Vite CLI directly below.
server.terminate()
server=subprocess.Popen(['node.exe',str(root/'frontend'/'node_modules'/'vite'/'bin'/'vite.js'),'preview','--host','127.0.0.1','--port','5297','--strictPort'],cwd=root/'frontend',stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
errors=[]
checks={}
try:
 with sync_playwright() as p:
  browser=p.chromium.launch(channel='chrome',args=['--force-high-performance-gpu','--use-angle=d3d11'])
  page=browser.new_page(viewport={'width':1440,'height':900},device_scale_factor=1)
  page.on('pageerror',lambda e:errors.append(str(e)))
  page.on('console',lambda m:errors.append(m.text[:200]) if m.type=='error' else None)
  time.sleep(2)
  start=time.monotonic()
  page.goto('http://127.0.0.1:5297/',wait_until='domcontentloaded')
  page.wait_for_function('window.cityState&&!cityState.busy',timeout=60000)
  st=page.evaluate('cityState')
  checks['first_view']={'elapsed_s':round(time.monotonic()-start,3),'mode':st['mode'],'graphics':st['graphics'],'frame':st['frame']}
  page.screenshot(path=out/'launch.jpg',quality=88)
  page.mouse.wheel(0,1250)
  page.wait_for_timeout(1800)
  page.wait_for_function('window.cityState&&!cityState.busy',timeout=45000)
  end=page.evaluate('cityState')
  checks['scroll']={'before_progress':st['progress'],'after_progress':end['progress'],'pose_changed':st['pose']!=end['pose']}
  page.screenshot(path=out/'journey.jpg',quality=88)
  page.select_option('#toolsMode','Command')
  page.wait_for_timeout(600)
  checks['command']={'panel_visible':page.locator('#panel').is_visible(),'mode':page.evaluate('cityState.mode')}
  page.screenshot(path=out/'command.jpg',quality=88)
  checks['open_world_controls_absent']=page.locator('#playNow').count()==0 and page.locator('#play').count()==0
  browser.close()
 checks['errors']=errors
 checks['passes']=checks['scroll']['pose_changed'] and checks['command']['panel_visible'] and checks['open_world_controls_absent'] and not errors
finally:
 server.terminate()
 (out/'smoke.json').write_text(json.dumps(checks,indent=2))
 print(json.dumps(checks,indent=2))
