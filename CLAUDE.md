# Project context
Read README.md first. Ideas/PPT submission is due 30 December 2026.

## Status (26 December 2026)
Done: dashboard design, trained detector, initial GitHub upload.
To verify: the expanded network in graph/network.py (expected: 12 devices, 3 attack paths, risk 96, then 0 after blocking).
To do:
- response/response.py: fewest cuts that protect critical devices while keeping normal traffic
- graph/visual.py: highlight attack paths, add a legend
- PPT: problem, solution, architecture, challenges, future scope, business model (optional)
- Optional: PortScan detection, live link on Streamlit Community Cloud

## Rules
- recommend() returns a list of (source, destination) links; app.py relies on this.
- Keep the device names used in data/sample_traffic.csv.
- Claim only what actually runs.

## Handover
After each change, commit with a clear message and update Status above.
