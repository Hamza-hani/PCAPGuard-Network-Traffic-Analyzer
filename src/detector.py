
import pandas as pd
from collections import Counter
from .utils.domain import shannon_entropy

def run_detections(df: pd.DataFrame):
    alerts = []

    if df.empty:
        return pd.DataFrame(alerts)

    # Rare ports
    port_counts = Counter(df["dst_port"])
    for p, c in port_counts.items():
        if c > 20 and p not in [80, 443, 53, 22]:
            alerts.append(("RARE_PORT", "MEDIUM", f"Port {p} repeated {c} times"))

    # Beaconing
    grouped = df.groupby(["src_ip", "dst_ip", "dst_port"])
    for k, g in grouped:
        if len(g) > 10:
            alerts.append(("BEACONING", "HIGH", f"Repeated traffic to {k[1]}:{k[2]}"))

    # DNS entropy
    dns = df[df["dns_qname"].notna()]
    for d in dns["dns_qname"]:
        label = d.split(".")[0]
        if shannon_entropy(label) > 3.5:
            alerts.append(("DNS_ENTROPY", "MEDIUM", f"Suspicious domain {d}"))

    return pd.DataFrame(alerts, columns=["rule", "severity", "details"])
