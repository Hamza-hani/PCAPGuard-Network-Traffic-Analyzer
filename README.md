# 🛰️ PCAPGuard — Offline & Live Malware Traffic Analyzer (PCAP)

> ⚠️ **Educational & Defensive Use Only**  
> This project does NOT generate malware or attacks.  
> It only analyzes **network traffic** to detect **malware-like behavior patterns** for learning and research.

---

## 🎯 Project Objective

The objective of PCAPGuard is to build a **SOC-style network traffic analysis system** that can:

- Analyze saved PCAP files (offline forensics)
- Capture live network traffic
- Detect suspicious malware communication patterns
- Generate alerts and investigation data
- Display results in a dashboard

This project simulates how **Blue Teams and SOC Analysts** investigate incidents using packet captures.

---

## 🧠 Problem Statement

Modern malware communicates with Command & Control (C2) servers using hidden patterns such as:

- Periodic beaconing traffic
- Random-looking DNS domains (DGA)
- Port scanning behavior
- Unusual outbound ports

Traditional signature-based antivirus systems may fail against:

- New malware variants
- Encrypted traffic
- Obfuscated payloads

Students usually learn about these attacks theoretically but do not understand:

- How they appear in real packet data
- How detection rules are built

There is a need for a **behavior-based PCAP analysis tool** for learning network forensics.

---

## ✅ Proposed Solution

PCAPGuard is designed as a **behavior-based detection system** that:

1. Reads packets from a PCAP file or live capture
2. Extracts traffic features:
   - IP addresses
   - Ports
   - DNS queries
   - Packet frequency
3. Applies heuristic detection rules
4. Generates alerts
5. Displays findings in a Streamlit dashboard

This follows a real-world SOC workflow:

**Capture → Analyze → Detect → Alert → Investigate**

---

## ⚙️ System Architecture

### Input
- Offline: `.pcap` files
- Live: Network interface packets

### Processing
- Packet parsing (Scapy)
- Feature extraction
- Rule-based detection

### Output
- `outputs/flows.csv` — traffic records
- `outputs/alerts.csv` — security alerts
- Dashboard visualization

---

## 🔥 Detection Techniques Implemented

| Rule | Description |
|--------|------------|
| BEACONING | Repeated traffic to same server and port |
| DNS_ENTROPY | High randomness in domain names (DGA-like) |
| PORT_SCAN | Multiple ports accessed quickly |
| RARE_PORT | Unusual outbound ports repeating |

These rules simulate how EDR and NIDS systems flag suspicious traffic.

---

## 🛠️ Tech Stack

- **Language:** Python 3.12
- **Packet Parsing:** Scapy
- **Data Processing:** Pandas
- **Dashboard:** Streamlit
- **Capture:** Npcap (Windows live mode)

---

## ⚠️ Windows Live Capture Requirement

To use **Live Capture mode on Windows**:

1. Install **Npcap**
2. During install, tick:
   - ✔ WinPcap API Compatible Mode
3. Preferably run terminal as **Administrator**

Offline PCAP mode works without Npcap.

---

## 📁 Project Structure

PCAPGuard/
analyze_pcap.py
live_capture.py
app_streamlit.py
requirements.txt
README.md

src/
parser.py
detector.py
utils/domain.py

data/pcaps/ # offline PCAP files
outputs/
captures/ # live captured PCAPs
reports/

yaml
Copy code

---

## 🚀 How to Run

### 🔹 Step 1 — Install Dependencies
```bash
pip install -r requirements.txt
🔹 Step 2 — Start Dashboard
bash
Copy code
python -m streamlit run app_streamlit.py
Open in browser:

arduino
Copy code
http://localhost:8501
🟢 Offline PCAP Mode
Place PCAP file in:

bash
Copy code
data/pcaps/
Select Offline PCAP mode

Enter PCAP path

Click Analyze

🔴 Live Capture Mode
Select Live Capture

Choose network interface (Wi-Fi / Ethernet)

Set capture duration (e.g., 15 seconds)

Click Capture + Analyze

Browse internet during capture to generate traffic

Captured PCAPs are saved in:

bash
Copy code
outputs/captures/
🧪 Testing Scenarios
You can test detection using:

Normal browsing traffic

Port scanning tools (lab only)

Public malware PCAP datasets

Alerts appear in:

Dashboard

outputs/alerts.csv

📝 Documentation
Investigation report template can be created in:

Copy code
reports/
Include:

PCAP source

Alerts observed

Detection rules triggered

Risk analysis

Recommendations

🎓 Learning Outcomes
After completing this project, students will understand:

How malware traffic looks at packet level

How SOC analysts inspect PCAP files

Behavior-based detection concepts

Network forensic workflows

Security dashboard building

This project is suitable for:

Cybersecurity students

SOC analyst practice

Network security labs

🚧 Limitations
No threat-intel feed integration

No TLS fingerprinting

No payload inspection

Heuristic rules may produce false positives

This is a learning prototype, not enterprise IDS software.

🔮 Future Enhancements
IOC matching (malware IP/domain lists)

TLS JA3 fingerprinting

SIEM integration (JSON export)

Auto firewall blocking

Machine learning anomaly detection

👨‍💻 Developers
Name	LinkedIn	GitHub
Muhammad Hamza Kamran	🔗 https://www.linkedin.com/in/hamza-kamran-271872297/ 🐙 https://github.com/Hamza-hani
