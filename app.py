"""Local research demonstrator; not a Facebook integration or production service."""
import argparse, base64, json, threading, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs
from uuid import uuid4

PHOTO=base64.b64decode('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+jR1sAAAAASUVORK5CYII=')
EVENTS=[]
LOCK=threading.Lock()
OWNER='''<!doctype html><meta charset="utf-8"><title>PDNS owner</title><h1>Owner notification feed</h1><p>Local demonstration: 250 ms polling</p><ul id="feed"></ul><script>
window.rendered={}; let seen=new Set(); async function poll(){try{let r=await fetch('/events',{cache:'no-store'}); for(let e of await r.json()){if(seen.has(e.id))continue;seen.add(e.id);let li=document.createElement('li');li.textContent='Download request: '+e.label;document.querySelector('#feed').append(li);requestAnimationFrame(()=>requestAnimationFrame(()=>{window.rendered[e.label]=performance.timeOrigin+performance.now()}));}}finally{setTimeout(poll,250)}}poll();</script>'''
VIEWER='''<!doctype html><meta charset="utf-8"><title>PDNS viewer</title><h1>Download sample photo</h1><input id="label" value="manual"><button id="download">Download</button><script>window.started={};document.querySelector('#download').onclick=()=>{let label=document.querySelector('#label').value;window.started[label]=performance.timeOrigin+performance.now();let a=document.createElement('a');a.href='/download?label='+encodeURIComponent(label);a.download='sample.png';a.click();};</script>'''
class Handler(BaseHTTPRequestHandler):
    def reply(self,body,kind,status=200,extra=None):
        self.send_response(status);self.send_header('Content-Type',kind);self.send_header('Content-Length',str(len(body)));self.send_header('Cache-Control','no-store')
        for k,v in (extra or {}).items():self.send_header(k,v)
        self.end_headers();self.wfile.write(body)
    def do_GET(self):
        u=urlparse(self.path)
        if u.path=='/owner':self.reply(OWNER.encode(),'text/html; charset=utf-8')
        elif u.path=='/viewer':self.reply(VIEWER.encode(),'text/html; charset=utf-8')
        elif u.path=='/events':
            with LOCK:body=json.dumps(EVENTS).encode()
            self.reply(body,'application/json')
        elif u.path=='/download':
            label=parse_qs(u.query).get('label',['anonymous'])[0][:100]
            with LOCK:EVENTS.append({'id':str(uuid4()),'label':label,'server_time_ns':time.time_ns()})
            self.reply(PHOTO,'image/png',extra={'Content-Disposition':'attachment; filename="sample.png"'})
        else:self.reply(b'Not found','text/plain',404)
    def log_message(self,*args):pass

def server(port=8765):return ThreadingHTTPServer(('127.0.0.1',port),Handler)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--port',type=int,default=8765);a=p.parse_args();print(f'Owner: http://127.0.0.1:{a.port}/owner | Viewer: http://127.0.0.1:{a.port}/viewer');server(a.port).serve_forever()
