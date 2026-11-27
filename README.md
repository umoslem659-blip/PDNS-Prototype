# PDNS Research Prototype

Photo Download Notification System (PDNS): A standalone research prototype for post-download privacy transparency in social media.

## Prototype Overview

The prototype implements an HTTP download endpoint, event logging, and browser-based owner notifications. It operates locally and does not integrate with Facebook APIs.

## Experimental Results

A browser-level notification latency experiment was conducted using 30 trials.

| Metric | Result |
|---|---:|
| Total trials | 30 |
| Successful trials | 30 |
| Failed trials | 0 |
| Observed success rate | 100% |
| Mean latency | 138.54 ms |
| Median latency | 120.15 ms |
| Minimum latency | 9.80 ms |
| Maximum latency | 280.80 ms |
| Standard deviation | 88.32 ms |
| Polling interval | 250 ms |

## Experimental Environment

- Operating system: Windows 10
- Python: 3.12.10
- Chromium: 143.0.7499.4
- Playwright: 1.57.0
- Testing environment: Localhost

## Installation and Reproduction

Install Python 3.10 or later and execute:

```bash
python -m pip install -r requirements.txt
python -m playwright install chromium
python smoke_test.py
python latency_test.py --trials 30
```

New experimental results are generated in the results directory.

## Experimental Data

The recorded experimental files are publicly available:

- [Raw latency data](latency.csv)
- [Experimental summary](summary.json)

## Manual Demonstration

Run:

```bash
python app.py
```

Open the following URLs in separate browser windows:

- Owner: http://127.0.0.1:8765/owner
- Viewer: http://127.0.0.1:8765/viewer

Click Download in the viewer interface to generate a notification event.

## Measurement and Limitations

Latency was measured from the browser download click to the second requestAnimationFrame following notification insertion into the owner's DOM.

This measurement represents a browser rendering opportunity proxy rather than confirmed human-visible notification latency.

The experiment was conducted on localhost. It does not establish Facebook integration, production-scale performance, or universal download detection.

## Research Transparency

The prototype code and experimental scripts were developed with AI assistance. The recorded latency experiment was executed by the author.

This repository contains the new standalone implementation and its recorded experimental results, not the original source code of the earlier HTTP benchmark.
