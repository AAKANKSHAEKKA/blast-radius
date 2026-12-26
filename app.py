import pandas as pd
import streamlit as st

from detector.detector import detect
from graph.network import attack_paths, build_network, risk_score
from graph.visual import to_dot
from response.response import recommend

st.set_page_config(page_title="BlastRadius", layout="wide")

traffic = pd.read_csv("data/sample_traffic.csv")
network = build_network()
compromised = detect(traffic)

with st.sidebar:
    st.header("Response")
    options = [n for n in sorted(network.nodes) if n not in ("Database", "BackupServer")]
    extra = st.selectbox("Simulate compromise", ["None"] + options)
    if extra != "None":
        compromised = compromised | {extra}
    apply = st.toggle("Apply recommended block")
    suggestion = recommend(network, compromised)
    st.write("Suggested links to block:")
    for a, b in suggestion:
        st.write(f"- {a} to {b}")

blocked = suggestion if apply else []
contained = network.copy()
contained.remove_edges_from(blocked)
paths = attack_paths(contained, compromised)
before = risk_score(attack_paths(network, compromised))
risk = risk_score(paths)

st.title("BlastRadius")
st.write("Detect an intrusion, see where it can spread, and stop it.")

if paths:
    st.error("Critical devices can be reached from: " + ", ".join(sorted(compromised)))
else:
    st.success("No route to critical devices.")

a, b, c = st.columns(3)
a.metric("Compromised devices", len(compromised), border=True)
b.metric("Attack paths", len(paths), border=True)
c.metric("Risk score", f"{risk}/100", delta=(risk - before) or None,
         delta_color="inverse", border=True)

left, right = st.columns([2, 1])
with left.container(border=True):
    st.subheader("Network map")
    st.graphviz_chart(to_dot(network, compromised, paths, blocked))
    st.caption("Red: compromised. Dashed line: blocked link.")
with right.container(border=True):
    st.subheader("Attack paths")
    for path in paths:
        st.write(" to ".join(path))
    if not paths:
        st.write("None.")

with st.expander("Traffic records"):
    st.dataframe(traffic, hide_index=True)
