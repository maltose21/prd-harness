from pathlib import Path
from http.server import BaseHTTPRequestHandler, HTTPServer
import sys

root=Path(sys.argv[1]);port=int(sys.argv[2])
allowed={f'/{name}.html':root/name/'process/eval-report.html' for name in ['first','second']}
allowed.update({f'/{name}-process.html':root/name/'process/process-report.html' for name in ['first','second']})
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        route=self.path.split('?',1)[0]
        if route in allowed:
            data=allowed[route].read_bytes()
        elif route in ['/first-narrow','/second-narrow']:
            name=route.split('-')[0][1:]
            data=f'<!doctype html><html lang="zh"><meta charset="utf-8"><title>390px版式核验</title><body style="margin:0;background:#ddd"><iframe title="390px报告" src="/{name}.html" style="display:block;width:390px;height:1000px;border:0"></iframe></body></html>'.encode()
        else:
            self.send_error(404);return
        self.send_response(200);self.send_header('Content-Type','text/html; charset=utf-8');self.send_header('Content-Length',str(len(data)));self.end_headers();self.wfile.write(data)
    def log_message(self,*args):pass
server=HTTPServer(('127.0.0.1',port),Handler)
print('Read-only report preview started',flush=True)
server.serve_forever()
