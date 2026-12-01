# Photo Download Notification System (PDNS)

## Research Overview

This repository accompanies the research paper entitled **Closing the Post-Download Privacy Gap in Social Media: Design and User Evaluation of a Photo Download Notification System**.

Author: Md Moslem Uddin  
Affiliation: Northern University Bangladesh

PDNS proposes a notification architecture designed to improve post-download transparency in social media. The standalone prototype demonstrates download-request detection, server-side event recording, and owner-facing notification presentation.

## Research Components

- Survey of 200 Facebook users in Bangladesh
- Initial evaluation of 30 browser trials
- Expanded evaluation of 500 browser trials
- Concurrent workload evaluation involving 1,720 HTTP requests
- Four polling configurations
- Five concurrency configurations

## Survey Findings

- Reported photo misuse exposure: 72.5%
- Strong support for download notifications: 86.5%
- None of the exploratory statistical tests reached statistical significance.

The survey measures reported experiences and stated preferences rather than verified victimization or actual adoption.

## Browser Latency Evaluation

| Polling interval (ms) | Trials | Mean latency (ms) | P95 latency (ms) |
|---:|---:|---:|---:|
| 100 | 125 | 75.14 | 128.78 |
| 250 | 125 | 147.87 | 277.98 |
| 500 | 125 | 269.13 | 529.88 |
| 1000 | 125 | 521.23 | 1010.96 |

- Total trials: 500
- Successful trials: 500
- Observed success rate: 100%
- Missing notifications: 0
- Duplicate notifications: 0
- Overall mean latency: 253.34 ms

Latency represents the interval from the download click to a browser rendering opportunity following notification insertion.

## Concurrent Workload Evaluation

| Concurrent clients | HTTP requests | Mean HTTP latency (ms) |
|---:|---:|---:|
| 1 | 20 | 1.55 |
| 5 | 100 | 2.58 |
| 10 | 200 | 4.62 |
| 20 | 400 | 7.40 |
| 50 | 1000 | 20.74 |

- Total HTTP requests: 1,720
- Successful requests: 1,720
- Missing server events: 0
- Duplicate server events: 0

HTTP response latency is distinct from browser notification-rendering latency.

## Repository Contents

| File | Description |
|---|---|
| app.py | Standalone PDNS prototype |
| latency_test.py | Original browser experiment |
| latency.csv | Original 30-trial results |
| summary.json | Original experimental summary |
| experiment_500.py | Expanded browser experiment |
| RUN_500.bat | Windows browser experiment runner |
| EXPERIMENT_500.md | Expanded experiment documentation |
| latency_500.csv | Raw results of 500 browser trials |
| summary_500.json | Expanded statistical summary |
| concurrent_test.py | Concurrent HTTP workload experiment |
| RUN_CONCURRENT.bat | Windows concurrent experiment runner |
| requests.csv | Request-level concurrent results |
| batches.csv | Batch-level concurrent results |
| summary_concurrent.json | Concurrent experiment summary |
| QUESTIONNAIRE.md | Documented 14-item survey questionnaire |

## Experimental Reproduction

For the expanded browser experiment on Windows, execute `RUN_500.bat`.

For the concurrent HTTP workload experiment on Windows, execute `RUN_CONCURRENT.bat`.

Python and the required dependencies must be installed. Repeated experiments may produce different latency measurements depending on hardware, operating system, browser configuration, and system load.

## Experimental Environments

The browser evaluation was conducted on Windows 10 using Python 3.12.10 and Chromium 143.0.7499.4.

The concurrent HTTP evaluation was conducted in a controlled Linux localhost environment using Python 3.13.5.

## Limitations

- Native Facebook integration has not been validated.
- The prototype records observable download requests, not confirmed file saves.
- Screenshots, browser caching, and off-platform redistribution are outside the demonstrated scope.
- Localhost experiments do not establish production-scale reliability.
- Observed success rates should not be interpreted as guarantees of future performance.
- Institutional ethics clearance remains unverified.

## Research Transparency

Experimental scripts, recorded measurements, statistical summaries, and the documented survey questionnaire are provided to support reproducibility and transparency. Individual participant responses and personal information are not included.

## AI Disclosure

AI tools assisted with manuscript preparation, statistical analysis, prototype development, experimental scripts, and documentation. The author is responsible for reviewing and verifying the research materials and reported findings.

## Contact

Md Moslem Uddin  
Northern University Bangladesh  
Email: umoslem659@gmail.com 
## Author-Run Windows Workload Validation

An additional workload experiment was independently executed by the author on 2 December 2026 using Windows 10 and Python 3.12.10.

The evaluation comprised 1,720 HTTP requests across five client configurations, with 20 batches per configuration.

| Clients | Requests | Successful | Success Rate (%) | Mean HTTP Latency (ms) |
|---:|---:|---:|---:|---:|
| 1 | 20 | 20 | 100 | 13.97 |
| 5 | 100 | 100 | 100 | 5.39 |
| 10 | 200 | 200 | 100 | 57.92 |
| 20 | 400 | 400 | 100 | 317.02 |
| 50 | 1000 | 849 | 84.9 | 500.40 |

### Overall Windows Results

- Total requests: 1,720
- Successful requests: 1,569
- Failed requests: 151
- Overall observed success rate: 91.22%
- Missing server events: 151
- Duplicate server events: 0
- Unexpected server events: 0

Mean HTTP latency was calculated from successful requests.

The Windows evaluation achieved complete success through the 20-client configuration but exhibited reduced reliability at 50 clients. Differences between the Linux and Windows measurements cannot be attributed solely to the operating system because hardware, scheduling, and execution conditions were not controlled across environments.

### Windows Experimental Data

- `requests_windows.csv`: Request-level measurements.
- `batches_windows.csv`: Batch-level measurements.
- `summary_concurrent_windows.json`: Experimental summary and environment information.

The original AI-assisted Linux experiment and the author-run Windows experiment are retained separately for transparency and reproducibility. These localhost experiments do not establish production-level reliability or native Facebook integration.
