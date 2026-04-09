#!/usr/bin/env python3
"""
SMARTBUYCART7 — ONE CLICK AUTOMATION
Run: python run.py
"""

import os
import sys
import argparse
from dotenv import load_dotenv

load_dotenv()

def print_banner():
    print("""
╔══════════════════════════════════════════════════════╗
║       SMARTBUYCART7 — LEAD GENERATION AUTOMATION     ║
║       Idigarai, Coimbatore | coimbatoreveedu.com     ║
╚══════════════════════════════════════════════════════╝
""")

def print_menu():
    print("What do you want to run?\n")
    print("  [1] 🚀 Launch ALL Meta Ad Campaigns (₹300/day)")
    print("  [2] 📋 Submit Backlinks to ALL Property Portals")
    print("  [3] 🔄 Full Run — Ads + Backlinks together")
    print("  [4] 📊 Check Campaign Performance")
    print("  [5] 📥 Fetch New Leads → Google Sheet + WhatsApp Alert")
    print("  [6] ⏸  Pause All Campaigns")
    print("  [7] ❌ Exit\n")

def main():
    print_banner()

    parser = argparse.ArgumentParser(description="SmartBuyCart7 Automation")
    parser.add_argument("--mode", choices=["ads", "backlinks", "all", "leads", "performance", "pause"],
                        help="Run specific mode directly")
    args = parser.parse_args()

    if args.mode:
        run_mode(args.mode)
        return

    print_menu()
    choice = input("Enter your choice (1-7): ").strip()

    modes = {
        "1": "ads",
        "2": "backlinks",
        "3": "all",
        "4": "performance",
        "5": "leads",
        "6": "pause",
        "7": "exit"
    }

    mode = modes.get(choice)
    if not mode or mode == "exit":
        print("\n👋 Exiting. Run python run.py anytime to restart.")
        sys.exit(0)

    run_mode(mode)

def run_mode(mode):
    if mode == "ads":
        from scripts.meta_ads import launch_all_campaigns
        launch_all_campaigns()

    elif mode == "backlinks":
        from scripts.backlinks import submit_all_portals
        submit_all_portals()

    elif mode == "all":
        from scripts.meta_ads import launch_all_campaigns
        from scripts.backlinks import submit_all_portals
        print("\n🚀 Starting Full Run — Meta Ads + Backlinks\n")
        launch_all_campaigns()
        submit_all_portals()

    elif mode == "performance":
        from scripts.performance import check_performance
        check_performance()

    elif mode == "leads":
        from scripts.leads import fetch_and_log_leads
        fetch_and_log_leads()

    elif mode == "pause":
        from scripts.meta_ads import pause_all_campaigns
        pause_all_campaigns()

if __name__ == "__main__":
    main()
