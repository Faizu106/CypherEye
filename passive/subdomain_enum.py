import requests
from datetime import datetime
import os

def subdomain_enum(project, target, output_dir):
    print("\n[+] Running Subdomain Enumeration (crt.sh)...")

    url = f"https://crt.sh/?q=%25.{target}&output=json"
    headers = {
        "User-Agent": "CypherEye-Recon-Tool"
    }

    subdomains = set()

    try:
        response = requests.get(url, headers=headers, timeout=15)

        if response.status_code != 200:
            print("[!] Failed to fetch data from crt.sh")
            return None

        data = response.json()

        for entry in data:
            name = entry.get("name_value")
            if name:
                for sub in name.split("\n"):
                    if "*" not in sub:
                        subdomains.add(sub.strip())

        subdomains = sorted(subdomains)

        result = []
        result.append("=========== SUBDOMAIN ENUMERATION ===========")
        result.append(f"Project    : {project}")
        result.append(f"Target     : {target}")
        result.append(f"Scan Time  : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        result.append(f"Total Found: {len(subdomains)}\n")

        for sub in subdomains:
            result.append(f" - {sub}")

        result.append("============================================")

        output_text = "\n".join(result)

        # Ensure directory exists
        os.makedirs(output_dir, exist_ok=True)

        file_path = os.path.join(output_dir, "subdomains.txt")
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(output_text)

        print(f"[✔] Found {len(subdomains)} subdomains")
        print(f"[✔] Saved to {file_path}")

        return output_text

    except Exception as e:
        print(f"[!] Subdomain enumeration failed: {e}")
        return None
