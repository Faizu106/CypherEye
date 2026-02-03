#!/usr/bin/env python3
# CypherEye - Reconnaissance Framework
# Author: Shah Faisal
# Version: 1.5

import sys
import os
from datetime import datetime
from core.passive_menu import passive_menu
from core.active_menu import active_menu
from core.full_recon import full_recon
from reports.html_report import generate_html_report


# ---------------- Banner ---------------- #
def show_banner():
    banner = r"""
   ██████╗██╗   ██╗██████╗ ██╗  ██╗███████╗██████╗ ███████╗██╗   ██╗███████╗
  ██╔════╝╚██╗ ██╔╝██╔══██╗██║  ██║██╔════╝██╔══██╗██╔════╝╚██╗ ██╔╝██╔════╝
  ██║      ╚████╔╝ ██████╔╝███████║█████╗  ██████╔╝█████╗   ╚████╔╝ █████╗
  ██║       ╚██╔╝  ██╔═══╝ ██╔══██║██╔══╝  ██╔══██╗██╔══╝    ╚██╔╝  ██╔══╝
  ╚██████╗   ██║   ██║     ██║  ██║███████╗██║  ██║███████╗   ██║   ███████╗
   ╚═════╝   ╚═╝   ╚═╝     ╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝╚══════╝   ╚═╝   ╚══════╝
                 CypherEye A Recon Framework For Tech Geeks
                        IT SOLERA LTD - Team Beta v1.5                            
    """
    print(banner)


# ---------------- Project Name ---------------- #
def get_project_name():
    project = input("\nEnter Project Name: ").strip()
    if not project:
        print("❌ Invalid project name. Exiting.")
        sys.exit(0)
    return project.replace(" ", "_")


# ---------------- Target Input ---------------- #
def get_target():
    target = input("Enter target domain or IP: ").strip()
    if not target:
        print("❌ Invalid target. Exiting.")
        sys.exit(0)
    return target


# ---------------- Output Directory ---------------- #
def create_output_dir(project, target):
    base_dir = "output"
    project_dir = os.path.join(base_dir, project)
    target_dir = os.path.join(project_dir, target.replace("/", "_"))

    os.makedirs(target_dir, exist_ok=True)

    with open(os.path.join(target_dir, "session.txt"), "w") as f:
        f.write(f"Project: {project}\n")
        f.write(f"Target: {target}\n")
        f.write(f"Scan Time: {datetime.now()}\n")

    return target_dir


# ---------------- Main Menu ---------------- #
def main_menu():
    print("\nChoose recon mode:")
    print("[1] Passive Recon")
    print("[2] Active Recon")
    print("[3] Full Recon")
    print("[4] Generate HTML Report")
    print("[5] Exit")

    choice = input("\nSelect option ➜ ").strip()
    return choice


# ---------------- Main Logic ---------------- #
def main():
    show_banner()

    project = get_project_name()
    target = get_target()
    output_dir = create_output_dir(project, target)

    while True:
        choice = main_menu()
        if choice == "1":
            passive_menu(project, target, output_dir)
        elif choice == "2":
            active_menu(project, target, output_dir)
        elif choice == "3":
            full_recon(project, target, output_dir)
        elif choice == "4":
            generate_html_report(project, target, output_dir)
        elif choice == "5":
            print("\n👋 Dont Blame the Tool, Blame ur Skills...")
            sys.exit(0)
        else:
            print("❌ Invalid option. Try again.")


# ---------------- Entry Point ---------------- #
if __name__ == "__main__":
    main()
