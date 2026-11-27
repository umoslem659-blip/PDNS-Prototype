"""Browser-click to owner DOM paint opportunity, not OS notification or saved-file confirmation."""
import argparse,csv,json,os,platform,statistics,threading,time,shutil
from pathlib import Path
from playwright.sync_api import sync_playwright
from app import server

def main():
    p=argparse.ArgumentParser();p.add_argument('--trials',type=int,default=30);p.add_argument('--chromium',default=shutil.which('chromium'));p.add_argument('--out',default='results');a=p.parse_args()
    out=Path(a.out);out.mkdir(exist_ok=True);s=server(0);threading.Thread(target=s.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{s.server_port}';rows=[]
    try:
        with sync_playwright() as pw:
            kw={'headless':True};
            if a.chromium:kw['executable_path']=a.chromium
            b=pw.chromium.launch(**kw);c=b.new_context(accept_downloads=True);owner=c.new_page();viewer=c.new_page();owner.goto(url+'/owner');viewer.goto(url+'/viewer');owner.wait_for_timeout(300)
            for i in range(a.trials):
                label=f'trial-{i+1}';viewer.locator('#label').fill(label)
                try:
                    with viewer.expect_download(timeout=5000) as d:viewer.locator('#download').click()
                    d.value.path();owner.wait_for_function('(label)=>window.rendered[label]!==undefined',arg=label,timeout=5000)
                    t0=viewer.evaluate('(label)=>window.started[label]',label);t1=owner.evaluate('(label)=>window.rendered[label]',label)
                    rows.append({'trial':i+1,'status':'ok','click_epoch_ms':t0,'owner_render_epoch_ms':t1,'latency_ms':round(t1-t0,3)})
                except Exception as e:rows.append({'trial':i+1,'status':type(e).__name__,'click_epoch_ms':'','owner_render_epoch_ms':'','latency_ms':''})
                owner.wait_for_timeout(40+(i*37)%190)
            version=b.version;b.close()
    finally:s.shutdown();s.server_close()
    with (out/'latency.csv').open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=['trial','status','click_epoch_ms','owner_render_epoch_ms','latency_ms']);w.writeheader();w.writerows(rows)
    vals=[r['latency_ms'] for r in rows if r['status']=='ok']; summary={'trials':len(rows),'successful':len(vals),'failed':len(rows)-len(vals),'poll_delay_ms':250,'browser':version,'platform':platform.platform(),'python':platform.python_version(),'clock':'browser performance.timeOrigin + performance.now; same host','endpoint':'second requestAnimationFrame after owner DOM insertion (paint opportunity proxy)','mean_ms':statistics.mean(vals) if vals else None,'median_ms':statistics.median(vals) if vals else None,'min_ms':min(vals) if vals else None,'max_ms':max(vals) if vals else None,'sd_ms':statistics.stdev(vals) if len(vals)>1 else None};(out/'summary.json').write_text(json.dumps(summary,indent=2));print(json.dumps(summary,indent=2))
if __name__=='__main__':main()
