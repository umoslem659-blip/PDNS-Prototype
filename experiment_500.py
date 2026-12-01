"""Four polling configurations; fresh server event log and browser context per configuration."""
import argparse,csv,json,math,platform,statistics,threading,random,shutil,sys
from pathlib import Path
from playwright.sync_api import sync_playwright
import app

def quantile(v,p):
    v=sorted(v); k=(len(v)-1)*p; i=int(k); return v[i]+(v[min(i+1,len(v)-1)]-v[i])*(k-i)
def summarize(rows):
    v=[r['latency_ms'] for r in rows if r['status']=='ok']; n=len(rows); k=len(v); p=k/n; z=1.95996398454; d=1+z*z/n; c=(p+z*z/(2*n))/d; h=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/d
    return dict(trials=n,successful=k,failed=n-k,success_rate=p,wilson_95=[max(0,c-h),min(1,c+h)],mean_ms=statistics.mean(v) if v else None,median_ms=statistics.median(v) if v else None,min_ms=min(v) if v else None,max_ms=max(v) if v else None,sd_ms=statistics.stdev(v) if len(v)>1 else None,p95_ms=quantile(v,.95) if v else None,p99_ms=quantile(v,.99) if v else None,missing_notifications=sum(r['owner_count']==0 for r in rows),duplicate_notifications=sum(max(0,r['owner_count']-1) for r in rows))
def main():
    p=argparse.ArgumentParser();p.add_argument('--out',default='results_500');p.add_argument('--chromium',default=shutil.which('chromium'));p.add_argument('--per-interval',type=int,default=125);a=p.parse_args();assert a.per_interval>0
    out=Path(a.out);out.mkdir(exist_ok=False);rows=[];rng=random.Random(2026);original=app.OWNER; intervals=[100,250,500,1000];rng.shuffle(intervals)
    with sync_playwright() as pw:
        b=pw.chromium.launch(headless=True,**({'executable_path':a.chromium} if a.chromium else {})); version=b.version
        for interval in intervals:
            app.OWNER=original.replace('250 ms polling',f'{interval} ms polling').replace('setTimeout(poll,250)',f'setTimeout(poll,{interval})'); assert app.OWNER!=original or interval==250
            with app.LOCK:app.EVENTS.clear()
            s=app.server(0);threading.Thread(target=s.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{s.server_port}';c=b.new_context(accept_downloads=True); group=[]
            try:
                owner=c.new_page();viewer=c.new_page();owner.goto(url+'/owner');viewer.goto(url+'/viewer');owner.wait_for_timeout(interval+100)
                for i in range(a.per_interval):
                    label=f'p{interval}-trial-{i+1}';r=dict(interval_ms=interval,trial=i+1,label=label,status='ok',click_epoch_ms=None,owner_render_epoch_ms=None,latency_ms=None,error='');viewer.locator('#label').fill(label);owner.wait_for_timeout(rng.randrange(interval+1))
                    try:
                        with viewer.expect_download(timeout=5000) as d:viewer.locator('#download').click()
                        d.value.path();owner.wait_for_function('(l)=>window.rendered[l]!==undefined',arg=label,timeout=5000)
                        t0=viewer.evaluate('(l)=>window.started[l]',label);t1=owner.evaluate('(l)=>window.rendered[l]',label);r.update(click_epoch_ms=t0,owner_render_epoch_ms=t1,latency_ms=round(t1-t0,3));assert t1>=t0
                    except Exception as e:r.update(status='failed',error=f'{type(e).__name__}: {e}',latency_ms=None)
                    group.append(r)
                    print(f'{interval} ms: {i+1}/{a.per_interval} {r["status"]}',flush=True)
                owner.wait_for_timeout(2*interval+100);texts=owner.locator('#feed li').all_text_contents()
                with app.LOCK: events=list(app.EVENTS)
                for r in group:
                    r['owner_count']=texts.count('Download request: '+r['label']);r['server_count']=sum(e['label']==r['label'] for e in events)
                rows.extend(group)
            finally:c.close();s.shutdown();s.server_close()
            with (out/'latency_500.csv').open('w',newline='',encoding='utf-8') as f:
                w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
        b.close()
    report=dict(browser=version,platform=platform.platform(),python=sys.version,seed=2026,configuration_order=intervals,endpoint='second requestAnimationFrame after owner DOM insertion; paint opportunity proxy',groups={str(i):summarize([r for r in rows if r['interval_ms']==i]) for i in sorted(intervals)},overall=summarize(rows));(out/'summary_500.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
if __name__=='__main__':main()
