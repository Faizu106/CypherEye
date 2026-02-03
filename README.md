# 🧿 Cypher Eye — Modular Reconnaissance & Intelligence Framework

Cypher Eye is a custom **Python‑based modular reconnaissance and intelligence gathering tool** developed for **penetration testing, cybersecurity learning, and authorized security assessments**.

It automates multiple reconnaissance phases such as **WHOIS lookup, DNS enumeration, subdomain discovery, port scanning, Nmap scanning, and automated HTML report generation** — all through a **simple interactive command‑line menu**.

**Created by Team Beta of ITSOLERA PVT LTD**

---

## 🔰 Tool Preview

![Cypher Eye Intro](screenshots/Pic_1.png)

---

## 🚀 Features

- Modular Architecture (each function in a separate file)
- Interactive Command‑Line Interface (Menu Based)
- Passive & Active Reconnaissance
- WHOIS Lookup
- DNS Enumeration
- Subdomain Discovery (crt.sh integration)
- Custom TCP Port Scanner
- Nmap Scan Integration
- Automatic HTML Report Generation
- Organized Output Directory
- Lightweight & Fast Execution
- Beginner‑Friendly for Cybersecurity Students
- Easy to Extend with New Modules

---

## 📂 Project Structure

CypherEye/
│
├── cyphereye.py
├── requirements.txt
├── LICENSE
│
├── active/
│ ├── nmap_scan.py
│ └── port_scan.py
│
├── passive/
│ ├── dns_enum.py
│ ├── subdomain_enum.py
│ ├── whois_lookup.py
│ └── init.py
│
├── core/
│ ├── active_menu.py
│ ├── passive_menu.py
│ └── full_recon.py
│
├── reports/
│ └── html_report.py
│
├── output/
│ └── <generated scan folders>
│
└── screenshots/
├── Pic_1.png
└── Pic_2.png


---

## ⚙️ Installation & Setup

### 1. Clone Repository


git clone https://github.com/yourusername/cyphereye.git

cd cyphereye


### 2. Create Virtual Environment


python -m venv venv


### 3. Activate Virtual Environment

**Windows**


venv\Scripts\activate


**Linux / macOS**


source venv/bin/activate


### 4. Install Dependencies


pip install -r requirements.txt


---

## 🧪 Usage

Run the main tool:



python cyphereye.py


After launching, the tool presents an **interactive menu** where the user can choose:

- Passive Recon  
- Active Recon  
- Full Recon  
- Generate Reports  
- Exit  

No command-line flags are required — everything works through the **on-screen options**.

---

## 📄 Reporting System

Cypher Eye automatically generates **structured output files** and an **HTML Report** after scans.

Report includes:

- Domain Information  
- DNS Records  
- WHOIS Details  
- Subdomains Found  
- Open Ports  
- Nmap Results  
- Scan Timestamp  

All reports are saved inside the **`output/`** directory in organized folders per project and target.

### Example Report Output

![Report Example](screenshots/Pic_2.png)

---

## 🔐 Security Notes

- Virtual Environment is excluded from version control
- Cache files ignored using `.gitignore`
- No API keys or credentials stored
- Designed strictly for **educational and authorized testing**

---

## 📋 Requirements

- Python 3.9+
- Windows / Linux / macOS
- Tested on Kali Linux & Windows

---

## 📦 Main Libraries Used

- `requests`
- `dnspython`
- `python-whois`
- `subprocess`
- `socket`
- `datetime`

---

## 👨‍💻 Author

**Team Beta — ITSOLERA PVT LTD**  
Cybersecurity Research & Development Team  

---

## ⚠️ Disclaimer

This tool is developed **strictly for educational and authorized security testing purposes only.**  
Do **NOT** use Cypher Eye against any system without explicit permission.  
The creators are **not responsible** for misuse or illegal activities.

---

## 📜 License

This project is licensed under the terms described in the **LICENSE** file included in this repository.
