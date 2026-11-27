# PDNS research prototype (new local implementation)
This is a new standalone demonstrator, not the recovered original code used for the manuscript's earlier experiments. It uses a bundled synthetic sample image, an HTTP download endpoint, in-memory event logging and a browser owner feed. No Facebook API, real user data, authentication, or production privacy safeguards are implemented. Run on localhost only.

## Setup
Install Python 3.10+ and run these commands in a terminal in this folder:
```
python -m pip install -r requirements.txt
python -m playwright install chromium
python smoke_test.py
python latency_test.py --trials 30
```
If a system Chromium is installed the test uses it; optionally specify `--chromium /path/to/chromium`. Results are written to `results/latency.csv` and `results/summary.json`. Failed trials are retained. The metric is elapsed browser click to the second animation frame after the owner feed inserts the matching notification, using same-host browser epoch timestamps. This is a browser rendering opportunity proxy, not verified human-visible display, OS push notification latency, or Facebook performance. Polling interval is 250 ms. Report failures and environment alongside results.

## Manual demo
Run `python app.py`, open http://127.0.0.1:8765/owner and http://127.0.0.1:8765/viewer in two browser windows, then click Download in the viewer.

## Validation status
The browser benchmark could not be run to completion in the authoring environment: Chromium blocked navigation to localhost (ERR_BLOCKED_BY_ADMINISTRATOR). No browser latency data are supplied. Run the test on your own computer before reporting any results. Do not substitute results from this new implementation for the original prototype without clearly distinguishing versions.

## GitHub
Create a repository, review the code and upload these files. Do not upload personal survey records or secrets. Cite the actual repository URL and commit after publication. No repository has been created by this package.
