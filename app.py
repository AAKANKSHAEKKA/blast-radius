import pandas as pd
import streamlit as st

from detector.detector import detect
from graph.network import attack_paths, build_network, risk_score
from graph.visual import to_dot
from response.response import recommend

st.set_page_config(page_title="BlastRadius", layout="wide")
st.title("BlastRadius")
st.write("Detect an intrusion, see where it can spread, and stop it.")

traffic = pd.read_csv("data/sample_traffic.csv")
network = build_network()
compromised = detect(traffic)

blocked = []
if st.toggle("Apply recommended block"):
    blocked = recommend(network, compromised)

contained = network.copy()
contained.remove_edges_from(blocked)
paths = attack_paths(contained, compromised)

left, right = st.columns(2)
left.metric("Compromised devices", len(compromised))
right.metric("Risk score", risk_score(paths))

st.graphviz_chart(to_dot(network, compromised, paths, blocked))

st.subheader("Attack paths")
for path in paths:
    st.write(" to ".join(path))
if not paths:
    st.success("No route to critical devices.")

st.subheader("Traffic")
st.dataframe(traffic)
