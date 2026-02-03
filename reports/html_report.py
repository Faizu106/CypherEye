import os
from datetime import datetime


def read_file(path):
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            return f.read()
    return "No data available."


def generate_html_report(project, target, output_dir):
    print("\n[+] Generating HTML Report...")

    # Ensure output directory exists
    os.makedirs(output_dir, exist_ok=True)

    pentester = input("Enter Pentester Name: ").strip()
    if not pentester:
        pentester = "Unknown Pentester"

    whois_data = read_file(f"{output_dir}/whois.txt")
    dns_data = read_file(f"{output_dir}/dns_enum.txt")
    sub_data = read_file(f"{output_dir}/subdomains.txt")
    port_data = read_file(f"{output_dir}/port_scan.txt")
    nmap_data = read_file(f"{output_dir}/nmap_scan.txt")

    # -------- SMART SCORING --------
    score = 40

    if "OPEN" in port_data.upper():
        score += 15

    if "Total Found" in sub_data or len(sub_data.splitlines()) > 5:
        score += 15

    if "NMAP" in nmap_data.upper():
        score += 20

    if "No data available" not in whois_data:
        score += 5

    if "No data available" not in dns_data:
        score += 5

    if score > 100:
        score = 100

    formatted_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    html_content = f"""
<!DOCTYPE html>
<html>
<head>
<title>CypherEye Report</title>
<style>
body {{
    font-family: Arial, sans-serif;
    background: #0f172a;
    color: white;
    padding: 20px;
}}

h1, h2 {{
    color: #38bdf8;
}}

.card {{
    background: #1e293b;
    padding: 20px;
    margin-bottom: 20px;
    border-radius: 12px;
    box-shadow: 0 0 12px rgba(0,0,0,0.3);
}}

pre {{
    background: black;
    padding: 15px;
    overflow-x: auto;
    border-radius: 8px;
    white-space: pre-wrap;
}}

.circle {{
    width: 160px;
    height: 160px;
    border-radius: 50%;
    background: conic-gradient(#38bdf8 {score}%, #334155 {score}%);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 28px;
    font-weight: bold;
}}

.center {{
    display: flex;
    justify-content: center;
}}
</style>
</head>

<body>

<h1>CypherEye Reconnaissance Report</h1>

<div class="card">
<b>Project:</b> {project}<br>
<b>Pentester:</b> {pentester}<br>
<b>Target:</b> {target}<br>
<b>Date:</b> {formatted_date}
</div>

<div class="card center">
<div class="circle">{score}%</div>
</div>

<div class="card">
<h2>WHOIS Information</h2>
<pre>{whois_data}</pre>
</div>

<div class="card">
<h2>DNS Enumeration</h2>
<pre>{dns_data}</pre>
</div>

<div class="card">
<h2>Subdomains</h2>
<pre>{sub_data}</pre>
</div>

<div class="card">
<h2>Port Scan</h2>
<pre>{port_data}</pre>
</div>

<div class="card">
<h2>Nmap Results</h2>
<pre>{nmap_data}</pre>
</div>

</body>
</html>
"""

    report_path = f"{output_dir}/report.html"

    with open(report_path, "w", encoding="utf-8") as f:
        f.write(html_content)

    print(f"[✔] HTML Report Generated → {report_path}")
