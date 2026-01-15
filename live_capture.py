
from pathlib import Path
from datetime import datetime
from scapy.all import sniff, wrpcap, get_if_list

def list_interfaces():
    return list(get_if_list())

def capture_live(seconds=15, iface=None, out_dir="outputs/captures"):
    Path(out_dir).mkdir(parents=True, exist_ok=True)
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    path = Path(out_dir) / f"live_{ts}.pcap"
    pkts = sniff(timeout=seconds, iface=iface)
    wrpcap(str(path), pkts)
    return str(path)
