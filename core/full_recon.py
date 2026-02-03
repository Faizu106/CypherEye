from passive.whois_lookup import run_whois
from passive.dns_enum import dns_lookup
from passive.subdomain_enum import subdomain_enum
from active.port_scan import port_scan
from active.nmap_scan import nmap_scan
from reports.html_report import generate_html_report


def full_recon(project, target, output_dir):
    print("\n🟡 Starting FULL RECON MODE")
    print("================================")

    print("\n[PASSIVE] WHOIS Lookup")
    run_whois(project, target, output_dir)

    print("\n[PASSIVE] DNS Enumeration")
    dns_lookup(project, target, output_dir)

    print("\n[PASSIVE] Subdomain Enumeration")
    subdomain_enum(project, target, output_dir)

    print("\n[ACTIVE] Custom TCP Port Scan")
    port_scan(project, target, output_dir)

    print("\n[ACTIVE] Nmap Scan")
    nmap_scan(project, target, output_dir)

    print("\n================================")
    print("✅ FULL RECON COMPLETED")
    print(f"📁 Results saved in: {output_dir}")

    # -------- AUTO REPORT OPTION -------- #
    choice = input("\nGenerate HTML report now? (y/n): ").strip().lower()
    if choice == "y":
        generate_html_report(project, target, output_dir)
