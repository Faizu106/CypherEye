import dns.resolver
from datetime import datetime
import os

def dns_lookup(project, target, output_dir):
    print("\n[+] Running DNS Enumeration...")

    record_types = ["A", "MX", "NS", "TXT"]
    results = []

    results.append("=============== DNS ENUMERATION ===============")
    results.append(f"Project    : {project}")
    results.append(f"Target     : {target}")
    results.append(f"Scan Time  : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

    for record in record_types:
        try:
            answers = dns.resolver.resolve(target, record)
            results.append(f"[{record} Records]")
            for rdata in answers:
                results.append(f"  - {rdata}")
            results.append("")
        except Exception as e:
            results.append(f"[{record} Records]")
            results.append(f"  - No records found or error: {e}\n")

    results.append("==============================================")

    output_text = "\n".join(results)

    # Ensure output directory exists
    os.makedirs(output_dir, exist_ok=True)

    file_path = os.path.join(output_dir, "dns_enum.txt")
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(output_text)

    print("[✔] DNS Enumeration completed")
    print(f"[✔] Saved to {file_path}")

    return output_text
