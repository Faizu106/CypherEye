import subprocess
from datetime import datetime
import shutil
import sys
import platform


def try_install_nmap():
    system = platform.system().lower()

    print("\nAttempting to install Nmap...")

    try:
        if system == "windows":
            print("Please download Nmap manually from: https://nmap.org/download.html")
            return False

        elif system == "linux":
            subprocess.run(["sudo", "apt", "install", "-y", "nmap"])
            return True

        elif system == "darwin":  # macOS
            subprocess.run(["brew", "install", "nmap"])
            return True

    except:
        return False

    return False


# -------- UPDATED SIGNATURE -------- #
def nmap_scan(project, target, output_dir):
    print("\n[+] Starting Nmap Scan...")

    # -------- CHECK NMAP -------- #
    if not shutil.which("nmap"):
        print("\n[!] Nmap is not installed or not in PATH.")
        choice = input("Do you want to install Nmap now? (y = install / s = skip): ").strip().lower()

        if choice == "y":
            installed = try_install_nmap()
            if not installed or not shutil.which("nmap"):
                print("[!] Installation failed or manual install required. Skipping Nmap scan.")
                return None
        else:
            print("[!] Skipping Nmap scan.")
            return None

    scan_time = datetime.now()
    output_file = f"{output_dir}/nmap_scan.txt"

    cmd = [
        "nmap",
        "-sS",
        "-sV",
        "-Pn",
        "-T4",
        target
    ]

    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=300
        )

        output = []
        output.append("============= NMAP SCAN RESULTS =============")
        output.append(f"Project   : {project}")
        output.append(f"Target    : {target}")
        output.append(f"Scan Time : {scan_time}\n")
        output.append(result.stdout)
        output.append("============================================")

        final_output = "\n".join(output)

        with open(output_file, "w") as f:
            f.write(final_output)

        print("[✔] Nmap scan completed")
        print(f"[✔] Saved to {output_file}")

        return final_output

    except subprocess.TimeoutExpired:
        print("[!] Nmap scan timed out")
        return None

    except Exception as e:
        print(f"[!] Nmap scan failed: {e}")
        return None
