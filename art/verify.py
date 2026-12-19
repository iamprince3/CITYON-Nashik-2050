"""Serve the current production build privately for the lifetime of a QA script."""
from functools import partial
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from threading import Thread
import sys,runpy
class Static(SimpleHTTPRequestHandler):
 def log_message(self,*args):pass
server=ThreadingHTTPServer(('127.0.0.1',5196),partial(Static,directory='frontend/dist'))
Thread(target=server.serve_forever,daemon=True).start()
sys.argv=sys.argv[1:]
try:runpy.run_path('art/'+sys.argv[0]+'.py',run_name='__main__')
finally:server.shutdown();server.server_close()
