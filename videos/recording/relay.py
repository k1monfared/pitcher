# Carries phone<->watch messages between the emulator and the Garmin simulator. Phone: JSON lines on 7399. Watch: HTTP on 7398.
import socketserver,threading,json,queue,http.server,time
toW=queue.Queue(); phones=set(); L=threading.Lock(); last=[None]
class P(socketserver.StreamRequestHandler):
    def handle(s):
        phones.add(s.wfile)
        try:
            for l in s.rfile: print(f'{time.time():.2f} phone->watch',l.decode().strip(),flush=True); toW.put(json.loads(l))
        finally: phones.discard(s.wfile)
class W(http.server.BaseHTTPRequestHandler):
    protocol_version='HTTP/1.1'
    def out(s,o):
        b=json.dumps(o).encode(); s.send_response(200); s.send_header('Content-Type','application/json'); s.send_header('Content-Length',str(len(b))); s.end_headers(); s.wfile.write(b)
    def do_GET(s):
        try: m=toW.get(timeout=.8)
        except queue.Empty: m={'m':0}
        s.out(m)
    def do_POST(s):
        b=s.rfile.read(int(s.headers.get('Content-Length',0))); s.out({'m':0}); print(f'{time.time():.2f} watch->phone',b.decode(),flush=True)
        for p in list(phones):
            try: p.write(json.dumps(json.loads(b)).encode()+b'\n'); p.flush()
            except Exception: phones.discard(p)
    def log_message(s,*a): pass
socketserver.ThreadingTCPServer.allow_reuse_address=True; http.server.ThreadingHTTPServer.allow_reuse_address=True
threading.Thread(target=socketserver.ThreadingTCPServer(('127.0.0.1',7399),P).serve_forever,daemon=True).start()
http.server.ThreadingHTTPServer(('127.0.0.1',7398),W).serve_forever()
