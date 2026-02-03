import whois
from datetime import datetime
import os

def run_whois(project, target, output_dir):
    print("\n[+] Running WHOIS lookup...")

    try:
        w = whois.whois(target)

        result = f"""
================ WHOIS INFORMATION ================
Project     : {project}
Target      : {target}
Scan Time   : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

Domain Name : {w.domain_name}
Registrar   : {w.registrar}
Creation    : {w.creation_date}
Expiration  : {w.expiration_date}
Name Servers:
{w.name_servers}
==================================================
"""

        # Ensure output directory exists
        os.makedirs(output_dir, exist_ok=True)

        file_path = os.path.join(output_dir, "whois.txt")
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(result)

        print("[✔] WHOIS lookup completed")
        print(f"[✔] Saved to {file_path}")

        return result

    except Exception as e:
        print(f"[!] WHOIS lookup failed: {e}")
        return None
