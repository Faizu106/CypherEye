from active.port_scan import port_scan
from active.nmap_scan import nmap_scan


def active_menu(target, output_dir):
    while True:
        print("\n🔴 Active Recon Modules")
        print("[1] TCP Port Scan (Custom)")
        print("[2] Nmap Scan (Service Detection)")
        print("[3] Back to Main Menu")

        choice = input("\nSelect module ➜ ").strip()

        if choice == "1":
            port_scan(target, output_dir)
        elif choice == "2":
            nmap_scan(target, output_dir)
        elif choice == "3":
            break
        else:
            print("❌ Invalid option. Try again.")
