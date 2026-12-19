from pathlib import Path
import os,sys,shutil
base=Path('evidence/phase03/final')
for name in (sys.argv[1:] or ['browser','phase02']):
 out=base/name
 out.mkdir(exist_ok=True)
 os.environ['CITYON_EVIDENCE']=str(out)
 shutil.copyfile('evidence/phase02/defaults.json',out/'defaults.json')
 script=Path('gis/scripts/'+name+'.py').read_text().replace("url='http://127.0.0.1:5173'","url='http://127.0.0.1:5196/?classic'").replace("out=Path('evidence/phase02')",f"out=Path('{out.as_posix()}')").replace("launch(channel='chrome')","launch(channel='chrome',downloads_path=str(Path('gis/raw').resolve()),args=['--force-high-performance-gpu','--use-angle=d3d11'])")
 exec(script,{})
