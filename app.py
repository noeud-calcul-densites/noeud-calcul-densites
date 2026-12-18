import os, json, hashlib, time
from http.server import BaseHTTPRequestHandler, HTTPServer
class H(BaseHTTPRequestHandler):
    def do_POST(self):
        debut=time.time(); data=json.loads(self.rfile.read(int(self.headers.get('Content-Length',0))))
        densites=[round(n/data["surface"],3) for n in data["densites"]]
        corps={"id":data.get("id"),"densites":densites,"noeud":"externe","duree":round(time.time()-debut,4)}
        corps["empreinte"]=hashlib.sha256(json.dumps(corps,sort_keys=True).encode()).hexdigest()
        b=json.dumps(corps).encode(); self.send_response(200); self.send_header('Content-Type','application/json'); self.end_headers(); self.wfile.write(b)
HTTPServer(('0.0.0.0',int(os.environ.get('PORT',10000))),H).serve_forever()
