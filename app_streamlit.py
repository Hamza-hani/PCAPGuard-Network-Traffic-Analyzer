
from pathlib import Path
import subprocess, sys
import pandas as pd
import streamlit as st
from live_capture import list_interfaces, capture_live

st.set_page_config(layout="wide")
st.title("🛰️ PCAPGuard — Offline + Live Malware Traffic Analyzer")

mode = st.radio("Mode", ["Offline PCAP", "Live Capture"], horizontal=True)
out_dir = st.text_input("Output Folder", "outputs")

if mode == "Offline PCAP":
    pcap = st.text_input("PCAP Path", "data/pcaps/sample.pcap")
    if st.button("Analyze"):
        subprocess.run([sys.executable, "analyze_pcap.py", "--pcap", pcap, "--out", out_dir])

else:
    iface = st.selectbox("Interface", ["(auto)"] + list_interfaces())
    secs = st.slider("Capture Seconds", 5, 60, 15)
    if st.button("Capture + Analyze"):
        p = capture_live(secs, None if iface=="(auto)" else iface, f"{out_dir}/captures")
        subprocess.run([sys.executable, "analyze_pcap.py", "--pcap", p, "--out", out_dir])

alerts = Path(out_dir)/"alerts.csv"
flows = Path(out_dir)/"flows.csv"

if alerts.exists():
    st.subheader("🚨 Alerts")
    st.dataframe(pd.read_csv(alerts))

if flows.exists():
    st.subheader("📦 Flows")
    st.dataframe(pd.read_csv(flows).tail(200))
