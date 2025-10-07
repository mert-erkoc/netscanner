# 🕵️‍♂️ NetScanner

A simple yet effective **ARP-based network scanner** 🔍  
Discovers active devices in a given IP range and lists their IP and MAC addresses.

---

## ⚙️ Requirements
- Python 3.8+
- Scapy → `pip install scapy`
- [Npcap](https://nmap.org/npcap/) for Windows  
  (Enable **WinPcap API-compatible Mode** during installation)  
- Run the script as **Administrator**.

---

## 🚀 Usage
```bash
python netscanner.py -i 192.168.1.1/24
