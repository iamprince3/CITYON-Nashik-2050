"""Record actual WebGL, UI and the master audio bus. Mux without a music bed."""
from review import args,url,out
from playwright.sync_api import sync_playwright
from pathlib import Path
import base64,subprocess,re,time,json,sys,imageio_ffmpeg
ff=imageio_ffmpeg.get_ffmpeg_exe()
doc='documentary' in sys.argv
label='documentary' if doc else 'walkthrough'
def duration(f):
 log=subprocess.run([ff,'-i',str(f)],capture_output=True).stderr.decode(errors='replace')
 a,b,c=re.search(r'Duration: (\d+):(\d+):([\d.]+)',log).groups()
 return float(a)*3600+float(b)*60+float(c)
def film():
 with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',args=args)
    size=dict(width=1600,height=900)
    ctx=b.new_context(viewport=size,record_video_dir='gis/raw',record_video_size=size)
    pg=ctx.new_page()
    errors=[]
    pg.on('pageerror',lambda e:errors.append(str(e)))
    pg.on('console',lambda m: errors.append(m.text[:320]) if m.type=='error' else None)
    pg.goto(url+('?prototype' if doc else ''))
    pg.wait_for_function('window.cityState&&!cityState.busy')
    print(pg.evaluate('cityState.graphics'),flush=True)
    pg.click('#sound')
    pg.wait_for_function('window.soundBus?.active')
    if doc:
        pg.add_style_tag(content="""#tools,#dock,#rail,#time,#filmTitle,#edition,header,#hint{display:none!important}#shot{position:fixed;bottom:8%;left:5%;color:white;text-shadow:0 1px 12px #000b;white-space:pre-line;font:500 30px Arial;letter-spacing:-1px;pointer-events:none}#shot::first-line{font:600 13px monospace;letter-spacing:3px}""")
        pg.evaluate("document.body.insertAdjacentHTML('beforeend','<div id=shot></div>')")
        pg.locator('#before').evaluate('e=>e.click()')
        pg.evaluate("view([295,-775,610,.68,.21,52])")
    pg.wait_for_timeout(750)
    pg.evaluate("""()=>{window.chunks=[];window.rec=new MediaRecorder(soundBus,{mimeType:'audio/webm;codecs=opus'});rec.ondataavailable=e=>chunks.push(e.data);rec.start(400)}""")
    begin=time.monotonic()
    def shot(title,sub,a,end,sec=5,weather='Day'):
        pg.select_option('#light',weather,force=True)
        pg.evaluate("""([title,a,b,seconds])=>new Promise(done=>{
        const el=document.querySelector('#shot');el.textContent=title
        el.animate([{opacity:0,transform:'translateY(10px)'},{opacity:1,transform:'none',offset:.19},{opacity:1,offset:.78},{opacity:0}],{duration:seconds*1000,fill:'both'})
        const start=performance.now()
        function render(now){
        const t=Math.max(0,Math.min(1,(now-start)/1000/seconds))
        if(title.startsWith('ENGINEERING')){
          const slider=document.getElementById('hour')
          slider.value=String(Math.floor(t*23))
          slider.dispatchEvent(new Event('input'))
        }
        view(a.map((v,i)=>v+(b[i]-v)*t))
        if(t<1)requestAnimationFrame(render);else done()
        }requestAnimationFrame(render)})""",[title+'\n'+sub,a,end,sec])
        print(title,round(time.monotonic()-begin,1),flush=True)
    if doc:
        shot('CITYON    /    NASHIK TODAY','The Godavari shapes the city.',[295,-775,610,.68,.21,52],[286,-780,360,.59,.37,48])
        pg.locator('#after').evaluate('e=>e.click()')
        shot('2050    /    A DESIGN SCENARIO','A shaded public riverbank',[248,-763,52,.24,-.19,58],[250,-763,26,.119,-.32,61],6,'Sunrise')
        shot('PANCHAVATI','', [387,-764,23,-.12,1.12,62],[387,-764,21,-.14,1.07,63],4)
        shot('COLLEGE ROAD','A research district at street scale',[-2200,-535,86,.28,-1.31,58],[-2200,-535,62,.21,-1.35,58],6)
        shot('','',[-2191,-542,15,-.19,-.44,61],[-2191,-542,13,-.17,-.46,62],4)
        bay=pg.evaluate('cityState.traffic.bay')
        from math import sin,cos
        def car_view(a):return [bay['x']+5.65*sin(a),bay['z']+5.65*cos(a),0,.163,a,42]
        shot('ELECTRIC MOBILITY','',car_view(.35),car_view(.73),4)
        shot('','',[-2217,-541.6,0,-.13,-2.035,68],[-2213.4,-539.8,0,-.16,-1.94,68],4)
        shot('GANGAPUR ROAD','Garden terraces above the street',[-3933,-1351,51,-.14,2.27,67],[-3933,-1351,46,-.12,2.28,67],5)
        shot('NASHIK ROAD','A proposed transit connection',[5291,5673,85,.21,-.54,59],[5291,5673,76,.19,-.62,59],5)
        shot('SATPUR','Solar roofs over the factory floor',[-7280,-249,87,.45,.9,60],[-7280,-249,67,.36,.98,60],4)
        shot('AMBAD','',[-5637,3768,82,.48,-.48,59],[-5637,3768,72,.45,-.52,59],4)
        pg.select_option('#toolsMode','Energy',force=True)
        pg.click('#dismiss')
        shot('ENGINEERING   /   SYNTHETIC DISTRICT','Power flows over a simulated day',[-2156,-539,357,1.05,.21,50],[-2156,-539,350,1.04,.39,49],5)
        pg.select_option('#toolsMode','Command',force=True)
        pg.select_option('#workspace',index=9)
        pg.wait_for_timeout(3700)
        pg.click('#dismiss')
        shot('CENTRAL NASHIK','An evening skyline',[-521,23,295,.26,.8,55],[-521,23,277,.23,.85,55],5,'Sunset')
        shot('CITYON    /    PRINCE KUMAR','Reimagining Nashik. Engineering Tomorrow.',[-2204,-529,37,.097,-2.14,61],[-2204,-529,47,.14,-2.17,60],6,'Night')
    else:
        pg.wait_for_timeout(1900)
        for i in range(1,10):
            pg.evaluate("""i=>new Promise(done=>{const start=performance.now(),y=scrollY,d=(document.documentElement.scrollHeight-innerHeight)*i/9-y
            function run(now){let t=Math.min(1,Math.max(0,(now-start)/3380));scrollTo(0,y+d*t);if(t===1)done();else requestAnimationFrame(run)}requestAnimationFrame(run)})""",i)
            pg.wait_for_timeout(1020)
            print('Journey',i,flush=True)
        pg.select_option('#district','0');pg.wait_for_timeout(4800)
        pg.select_option('#district','1');pg.wait_for_timeout(5600)
        pg.select_option('#district','2');pg.wait_for_timeout(5200)
        pg.select_option('#toolsMode','Walk');pg.wait_for_timeout(1400)
        pg.evaluate("document.activeElement.blur()");pg.keyboard.down('w');pg.wait_for_timeout(3100);pg.keyboard.up('w')
        pg.select_option('#toolsMode','Vehicle view');pg.wait_for_timeout(2200)
        pg.mouse.move(610,535);pg.mouse.down();pg.mouse.move(786,535,steps=48);pg.mouse.up()
        pg.wait_for_timeout(1150)
        pg.select_option('#toolsMode','Drive');pg.wait_for_timeout(1100)
        pg.evaluate("document.activeElement.blur()");pg.keyboard.down('w')
        pg.wait_for_timeout(5000);pg.keyboard.press('c');pg.wait_for_timeout(2900);pg.keyboard.up('w')
        pg.keyboard.down('s');pg.wait_for_timeout(1630);pg.keyboard.up('s')
        pg.keyboard.press('Escape');pg.wait_for_timeout(4400)
        pg.select_option('#toolsMode','Drone')
        pg.keyboard.down('w');pg.wait_for_timeout(1950);pg.keyboard.up('w');pg.wait_for_timeout(950)
    pg.wait_for_timeout(500)
    audio=pg.evaluate("""()=>new Promise(done=>{rec.onstop=()=>{const f=new FileReader();f.onload=()=>done(f.result.split(',')[1]);f.readAsDataURL(new Blob(chunks))};rec.stop()})""")
    sound=Path('gis/raw/'+label+'.opus.webm');sound.write_bytes(base64.b64decode(audio))
    source=pg.video.path()
    ctx.close()
    raw=Path('gis/raw/'+label+'.webm')
    source.replace(raw)
    b.close()
    log=subprocess.run([ff,'-hide_banner','-i',str(sound),'-af','volumedetect','-f','null','-'],capture_output=True).stderr.decode(errors='replace')
    peak=float(re.search(r'max_volume: ([-.\d]+) dB',log).group(1))
    gain=min(21,-2-peak)
    print('Peak dBFS',peak,'recording gain dB',gain)
    times=re.findall(r'time=(\d+):(\d+):([\d.]+)',log)
    a,z,c=times[-1];length=int(a)*3600+int(z)*60+float(c)
    offset=max(0,duration(raw)-length-.15)
    subprocess.run([ff,'-loglevel','error','-y','-ss',str(offset),'-i',str(raw),'-i',str(sound),'-c:v','libx264','-threads','4','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-af',f'volume={gain}dB','-shortest','-movflags','+faststart',str(out/(label+'.mp4'))],check=True)
    print(label,duration(out/(label+'.mp4')))
    assert not errors, errors
if __name__=='__main__':film()
