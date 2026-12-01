import app, csv, json, time, threading, statistics, platform, sys
from concurrent.futures import ThreadPoolExecutor
from urllib.request import urlopen
from collections import Counter
from pathlib import Path

def main():
    out=Path(__file__).resolve().parent/'results_concurrent'; out.mkdir(exist_ok=True)
    srv=app.server(0); srv.request_queue_size=128
    # server socket is already listening; adjust backlog for burst tests
    srv.socket.listen(128)
    threading.Thread(target=srv.serve_forever,daemon=True).start()
    base=f'http://127.0.0.1:{srv.server_port}'
    rows=[]; batches=[]
    try:
        for n in (1,5,10,20,50):
            for b in range(20):
                labels=[f'c{n}-b{b}-r{i}' for i in range(n)]
                barrier=threading.Barrier(n+1)
                def request(label):
                    barrier.wait(timeout=30); start=time.perf_counter()
                    try:
                        with urlopen(base+'/download?label='+label,timeout=30) as r:
                            ok=r.status==200 and r.read()==app.PHOTO
                    except Exception: ok=False
                    return label,ok,(time.perf_counter()-start)*1000
                with app.LOCK: app.EVENTS.clear()
                with ThreadPoolExecutor(max_workers=n) as pool:
                    fs=[pool.submit(request,l) for l in labels]; t=time.perf_counter(); barrier.wait(timeout=30); results=[f.result() for f in fs]; elapsed=time.perf_counter()-t
                with urlopen(base+'/events',timeout=30) as r: events=json.load(r)
                counts=Counter(e['label'] for e in events)
                for l,ok,ms in results: rows.append(dict(concurrency=n,batch=b,label=l,http_ok=int(ok),http_latency_ms=ms,event_count=counts[l]))
                batches.append(dict(concurrency=n,batch=b,seconds=elapsed,successful=sum(ok for _,ok,_ in results),unexpected_events=sum(v for k,v in counts.items() if k not in labels)))
            print(f'{n} concurrent clients: completed',flush=True)
    finally: srv.shutdown(); srv.server_close()
    for name,data in [('requests',rows),('batches',batches)]:
        with (out/f'{name}.csv').open('w',newline='') as f:
            w=csv.DictWriter(f,fieldnames=list(data[0])); w.writeheader(); w.writerows(data)
    summary={'platform':platform.platform(),'python':sys.version,'scope':'HTTP download responses and server event feed, not browser rendering','listen_backlog':128,'groups':{}}
    for n in (1,5,10,20,50):
        r=[x for x in rows if x['concurrency']==n]; b=[x for x in batches if x['concurrency']==n]; lat=[x['http_latency_ms'] for x in r if x['http_ok']]
        summary['groups'][str(n)]={'requests':len(r),'http_success':len(lat),'missing_events':sum(x['event_count']==0 for x in r),'duplicate_events':sum(max(0,x['event_count']-1) for x in r),'unexpected_events':sum(x['unexpected_events'] for x in b),'mean_http_ms':statistics.mean(lat) if lat else None,'throughput_success_per_s':sum(x['successful'] for x in b)/sum(x['seconds'] for x in b)}
    (out/'summary_concurrent.json').write_text(json.dumps(summary,indent=2)); print(json.dumps(summary,indent=2))
if __name__=='__main__': main()
