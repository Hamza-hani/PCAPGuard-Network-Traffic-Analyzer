
from dataclasses import dataclass
from pathlib import Path
from scapy.all import rdpcap
from scapy.layers.inet import IP, TCP, UDP
from scapy.layers.dns import DNS, DNSQR

@dataclass
class PacketRecord:
    ts: float
    src_ip: str
    dst_ip: str
    proto: str
    src_port: int
    dst_port: int
    length: int
    dns_qname: str | None = None

def parse_pcap(pcap_path: str):
    p = Path(pcap_path)
    if not p.exists():
        raise FileNotFoundError(f"PCAP not found: {pcap_path}")
    packets = rdpcap(str(p))
    out = []

    for pkt in packets:
        if IP not in pkt:
            continue
        ip = pkt[IP]
        ts = float(getattr(pkt, "time", 0.0))
        length = len(pkt)

        proto = "IP"
        sport = 0
        dport = 0

        if TCP in pkt:
            proto = "TCP"
            sport = int(pkt[TCP].sport)
            dport = int(pkt[TCP].dport)
        elif UDP in pkt:
            proto = "UDP"
            sport = int(pkt[UDP].sport)
            dport = int(pkt[UDP].dport)

        dns_qname = None
        if DNS in pkt and pkt[DNS].qd and DNSQR in pkt:
            qn = pkt[DNSQR].qname
            if isinstance(qn, bytes):
                qn = qn.decode(errors="ignore")
            dns_qname = str(qn)

        out.append(PacketRecord(ts, ip.src, ip.dst, proto, sport, dport, length, dns_qname))
    return out
