from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(channel='chrome')
 page=b.new_page(viewport=dict(width=1200,height=760))
 page.on('pageerror',lambda e:print(e))
 page.on('console',lambda m:print(m.text[:500]) if m.type=='error' else None)
 page.goto('http://127.0.0.1:5173/?prototype')
 page.wait_for_function('window.cityState&&!cityState.busy')
 for name,v in zip(['aerial','street','building','close','daylight'],[[-2200,-535,220,.7,.35,48],[-2230,-542,0,-.21,-2.02,73],[-2190,-540,96,.34,.29,50],[-2169,-531,44,.52,-.47,56],[-2200,-535,165,.25,-.7,49]]):
    page.evaluate('v=>view(v)',v)
    page.wait_for_timeout(400)
    page.screenshot(path='evidence/phase02/prototype-'+name+'.jpg')
    print(name,page.evaluate('cityState.triangles'))
 b.close()
