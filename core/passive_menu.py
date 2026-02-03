from passive.whois_lookup import run_whois
from passive.dns_enum import dns_lookup
from passive.subdomain_enum import subdomain_enum


def passive_menu(target, output_dir):
    while True:
        print("\n🟢 Passive Recon Modules")
        print("[1] WHOIS Lookup")
        print("[2] DNS Enumeration")
        print("[3] Subdomain Enumeration (crt.sh)")
        print("[4] Back to Main Menu")

        choice = input("\nSelect module ➜ ").strip()

        if choice == "1":
            run_whois(target, output_dir)
        elif choice == "2":
            dns_lookup(target, output_dir)
        elif choice == "3":
            subdomain_enum(target, output_dir)
        elif choice == "4":
            break
        else:
            print("❌ Invalid option. Try again.")
