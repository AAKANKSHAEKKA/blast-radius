# BlastRadius
Detects an intrusion, shows where it can spread, and suggests what to block.
Starter version: detection uses simple rules and the data is made up.

Detection uses a Random Forest trained on CICIDS2017 DDoS traffic. Device names in the demo are assigned by me.

## Run
    pip install -r requirements.txt
    streamlit run app.py

## Who does what
| Member | File | Task |
|---|---|---|
| 1 | graph/network.py | Bigger network, better risk score |
| 2 | detector/detector.py | Train the ML model (add new libraries to requirements.txt) |
| 3 | response/response.py | Smarter blocking recommendation |
| 4 | graph/visual.py | Better graph and UI; also lead the PPT |

Each member edits mainly their own file, to avoid conflicts.
