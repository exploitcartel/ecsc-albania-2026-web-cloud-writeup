"""Local re-creation of the three web challenges, written from my notes (NOT the real servers).
usage: mock_site.py <datadir>   ports: 28075 Flutsteuerung, 28093 Willkommen, 28147 Leaky Bucket"""
import base64, hashlib, hmac, io, json, sys, threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from PIL import Image
CMD = 'RUHR-OVERRIDE: Initiate Flood Barrier Emergency Protocol Zeta-9'
def b64u(b): return base64.urlsafe_b64encode(b).rstrip(b'=').decode()
def jwt():
    h = b64u(b'{"alg":"HS256","typ":"JWT"}'); p = b64u(json.dumps({'sub': 'scada-gw', 'cmd': CMD}).encode())
    return f'{h}.{p}.' + b64u(hmac.new(b'ruhr-demo-secret', f'{h}.{p}'.encode(), hashlib.sha256).digest())
SESSION = hashlib.sha256(b'session').hexdigest()[:32]
def jpg():
    e = Image.Exif(); e[0x013B] = '4ffc80fbb67003ad0af6}'; buf = io.BytesIO()
    Image.new('RGB', (640, 360), (60, 70, 85)).save(buf, 'JPEG', exif=e); return buf.getvalue()
FLUT = '''<!doctype html><html><head><title>Ruhr Flutsteuerung</title></head><body>
<h1>Ruhr Canal Flood Management</h1><p>Remote valve control.</p>
<!-- maintenance notice: remote override uses Header: X-Operator-Level: CHIEF-ENGINEER -->
</body></html>'''
class Base(BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def send(self, code, body, ctype='text/plain', extra=()):
        b = body if isinstance(body, bytes) else body.encode(); self.send_response(code); self.send_header('Content-Type', ctype)
        self.send_header('Content-Length', str(len(b)))
        for k, v in extra: self.send_header(k, v)
        self.end_headers(); self.wfile.write(b)
class Flut(Base):
    def do_GET(self):
        if self.path == '/': self.send(200, FLUT, 'text/html')
        elif self.path == '/api/commands': self.send(200, json.dumps({'token': jwt()}), 'application/json')
        else: self.send(404, 'not found')
    def do_POST(self):
        n = int(self.headers.get('Content-Length', 0)); self.rfile.read(n)
        lvl = self.headers.get('X-Operator-Level') == 'CHIEF-ENGINEER'; auth = (self.headers.get('Authorization') or '').startswith('Bearer ')
        if self.path == '/api/execute':
            if lvl and auth: self.send(200, json.dumps({'status': 'accepted', 'session_token': SESSION}), 'application/json', [('Set-Cookie', f'operator_session={SESSION}; Path=/')])
            else: self.send(403, '{"error":"operator level required"}', 'application/json')
        elif self.path == '/api/scada/emergency-override':
            if lvl and auth and f'operator_session={SESSION}' in (self.headers.get('Cookie') or ''):
                self.send(200, json.dumps({'status': 'override engaged', 'flag': 'ECSC_AL{4644640ec5524b23b8a63b4d29ce7a4e}'}), 'application/json')
            else: self.send(401, '{"error":"no operator session"}', 'application/json')
        else: self.send(404, 'not found')
class Will(Base):
    def do_GET(self):
        if self.path == '/': self.send(200, '<h1>Willkommen bei ECSC 2026</h1><img src="/ruhr.jpg">', 'text/html')
        elif self.path == '/ruhr.jpg': self.send(200, jpg(), 'image/jpeg')
        elif self.path == '/robots.txt': self.send(200, 'User-agent: *\nDisallow: /secret-kohlekeller/\n')
        elif self.path == '/secret-kohlekeller/notes.txt': self.send(200, 'RUNTQ19BTHs0MGI3OTliODVjMTE=\n')
        else: self.send(404, 'not found')
class Leak(Base):
    def do_GET(self):
        if self.path == '/assets/':
            self.send(200, '<html><head><title>Index of /assets/</title></head><body><h1>Index of /assets/</h1><hr><pre>\n<a href="logo.png">logo.png</a>\n<a href="style.css">style.css</a>\n<a href="backup_confidential_2026.txt.bak">backup_confidential_2026.txt.bak</a>\n</pre><hr></body></html>', 'text/html')
        elif self.path == '/assets/backup_confidential_2026.txt.bak': self.send(200, 'RuhrCloud GmbH backup\nflag: ECSC_AL{85bd74a3723d43988a07b0f34afa2454}\n')
        else: self.send(404, 'not found')
for port, H in ((28075, Flut), (28093, Will), (28147, Leak)): threading.Thread(target=ThreadingHTTPServer(('127.0.0.1', port), H).serve_forever, daemon=True).start()
threading.Event().wait()
