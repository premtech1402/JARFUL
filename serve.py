"""Local dev server: python3 serve.py  ->  http://localhost:8000
jarful.html is served unchanged on disk. A small stand-in for the Claude
'downloads' capability is injected so Export CSV works outside Claude."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

SHIM = b"""<script>window.claude={use:async n=>n!=='downloads'?null:{save:async({filename,data})=>{
const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([data],{type:'text/csv'}));
a.download=filename;a.click();URL.revokeObjectURL(a.href)}}};</script>"""

class H(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path.split('?')[0] not in ('/', '/jarful.html'):
            return self.send_error(404)
        body = Path(__file__).with_name('jarful.html').read_bytes().replace(b'<head>', b'<head>' + SHIM, 1)
        self.send_response(200)
        self.send_header('Content-Type', 'text/html; charset=utf-8')
        self.end_headers()
        self.wfile.write(body)

ThreadingHTTPServer(('127.0.0.1', 8000), H).serve_forever()
