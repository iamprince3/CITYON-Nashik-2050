from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 for args in [[],['--force-high-performance-gpu','--use-angle=d3d11'],['--use-angle=gl','--force-high-performance-gpu']]:
    b=p.chromium.launch(channel='chrome',args=args)
    page=b.new_page()
    print(args,page.evaluate("""()=>{const g=document.createElement('canvas').getContext('webgl2',{powerPreference:'high-performance'});return g?.getParameter(g.getExtension('WEBGL_debug_renderer_info').UNMASKED_RENDERER_WEBGL)}"""))
    b.close()
