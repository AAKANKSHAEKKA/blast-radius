# BlastRadius / AttackGraph

Detects an intrusion, shows where it can spread, and suggests what to block.
Built for the Dunesday hackathon, Track 1: Project Doomsday.

## The problem
Once one device is compromised, an attacker can move on to critical systems. Defenders need to know what is at risk and what to block first.

## How it works
1. A Random Forest model checks traffic records and flags attacking devices.
2. The network is modelled as a directed graph (NetworkX).
3. All routes from compromised devices to critical ones (Database, BackupServer) are found.
4. A heuristic gives a risk score from 0 to 100.
5. The app suggests links to block and shows the risk before and after.

## Model
Binary classification (normal or attack), trained on the CICIDS2017 Friday afternoon DDoS file with a 70/30 split. F1-score on held-out rows: 99.97%.

## Limitations
- Only trained on DDoS traffic from one test setup.
- The network is simulated and device names are assigned by us.
- Blocking is simulated, and currently cuts every outgoing link of a compromised device.
- Traffic is replayed from a sample file, not captured live.

## Run
    pip install -r requirements.txt
    python -m streamlit run app.py

## Retrain (optional)
Download MachineLearningCSV.zip from https://www.unb.ca/cic/datasets/ids-2017.html, put the Friday DDoS CSV in `data/`, then run `python detector/train.py`. This also regenerates `data/sample_traffic.csv`. Do not commit the large CSV.

## Structure
- `app.py`: Streamlit dashboard
- `detector/`: training script, saved model, detection
- `graph/network.py`: devices, links, attack paths, risk score
- `graph/visual.py`: network drawing
- `response/`: blocking recommendation
- `data/`: demo traffic

## Dataset citation
Sharafaldin, Lashkari and Ghorbani, "Toward Generating a New Intrusion Detection Dataset and Intrusion Traffic Characterization", ICISSP 2018.
