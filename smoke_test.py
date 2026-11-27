import json, threading, urllib.request
from app import server, PHOTO
s=server(0); threading.Thread(target=s.serve_forever,daemon=True).start(); base=f'http://127.0.0.1:{s.server_port}'
try:
    with urllib.request.urlopen(base+'/download?label=smoke') as r: assert r.read()==PHOTO
    with urllib.request.urlopen(base+'/events') as r: assert any(e['label']=='smoke' for e in json.load(r))
    print('PASS: sample download and matching server event')
finally:s.shutdown();s.server_close()
