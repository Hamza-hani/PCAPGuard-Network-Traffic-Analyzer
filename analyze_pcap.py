
import argparse
from pathlib import Path
import pandas as pd
from src.parser import parse_pcap
from src.detector import run_detections

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pcap", required=True)
    ap.add_argument("--out", default="outputs")
    args = ap.parse_args()

    out = Path(args.out)
    out.mkdir(exist_ok=True)

    records = [r.__dict__ for r in parse_pcap(args.pcap)]
    df = pd.DataFrame(records)

    flows = out / "flows.csv"
    alerts = out / "alerts.csv"

    df.to_csv(flows, index=False)
    run_detections(df).to_csv(alerts, index=False)

    print("Analysis done")

if __name__ == "__main__":
    main()
