from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(channel='chrome')
 page=b.new_page(viewport=dict(width=1280,height=800))
 page.on('pageerror',lambda e:print(e))
 page.on('console',lambda m:print(m.text[:350]))
 page.goto('http://127.0.0.1:5173')
 page.wait_for_function('window.cityState',timeout=20000)
 for i in [0,50,75]:
    page.evaluate(f'scrollTo(0,(document.documentElement.scrollHeight-innerHeight)*{i}/100)')
    page.wait_for_timeout(1200)
    print(page.evaluate('cityState'))
    page.screenshot(path=f'gis/raw/{i}.jpg')
 b.close()

