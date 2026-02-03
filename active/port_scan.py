import socket
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor

COMMON_PORTS = [
    21, 22, 23, 25, 53, 80, 110,
    139, 143, 443, 445, 3306, 3389
]

# -------- NEW: SERVICE MAP -------- #
COMMON_SERVICES = {
    21: "FTP",
    22: "SSH",
    23: "TELNET",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    139: "NetBIOS",
    143: "IMAP",
    443: "HTTPS",
    445: "SMB",
    3306: "MySQL",
    3389: "RDP"
}

TIMEOUT = 1
MAX_THREADS = 50


def scan_port(target_ip, port):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(TIMEOUT)
        result = sock.connect_ex((target_ip, port))
        sock.close()

        if result == 0:
            return port
    except:
        pass
    return None


# -------- UPDATED SIGNATURE -------- #
def port_scan(project, target, output_dir):
    print("\n[+] Starting THREADED TCP Port Scan...")

    try:
        target_ip = socket.gethostbyname(target)
        print(f"[+] Resolved {target} → {target_ip}")
    except socket.gaierror:
        print("[!] Failed to resolve target")
        return None

    open_ports = []

    with ThreadPoolExecutor(max_workers=MAX_THREADS) as executor:
        results = executor.map(
            lambda p: scan_port(target_ip, p),
            COMMON_PORTS
        )

    for port in results:
        if port:
            service = COMMON_SERVICES.get(port, "Unknown")
            print(f"[OPEN] {port} → {service}")
            open_ports.append((port, service))

    result_data = []
    result_data.append("========= THREADED PORT SCAN RESULTS =========")
    result_data.append(f"Project    : {project}")
    result_data.append(f"Target     : {target}")
    result_data.append(f"IP Address : {target_ip}")
    result_data.append(f"Scan Time  : {datetime.now()}\n")

    if open_ports:
        for port, service in open_ports:
            result_data.append(f" - Port {port} ({service}) OPEN")
    else:
        result_data.append("No open ports found")

    result_data.append("==============================================")

    output_text = "\n".join(result_data)

    file_path = f"{output_dir}/port_scan.txt"
    with open(file_path, "w") as f:
        f.write(output_text)

    print("[✔] Threaded port scan completed")
    print(f"[✔] Saved to {file_path}")

    return output_text
