"""
SCHEDULER — Run this on EasyPanel server
Automatically fetches leads every day at 9AM and 6PM IST
Run: python scheduler.py
"""

import schedule
import time
from datetime import datetime


def log(msg):
    print(f"[{datetime.now().strftime('%d/%m/%Y %H:%M:%S')}] {msg}")


def fetch_leads_job():
    log("⏰ Scheduled: Fetching new leads...")
    from scripts.leads import fetch_and_log_leads
    fetch_and_log_leads(since_hours=12)


def performance_job():
    log("⏰ Scheduled: Checking campaign performance...")
    from scripts.performance import check_performance
    check_performance(days=1)


if __name__ == "__main__":
    from dotenv import load_dotenv
    load_dotenv()

    log("🚀 SmartBuyCart7 Scheduler Started")
    log("   Leads fetched at 9:00 AM and 6:00 PM IST daily")
    log("   Performance checked at 8:00 PM IST daily")
    log("   Press Ctrl+C to stop\n")

    schedule.every().day.at("09:00").do(fetch_leads_job)
    schedule.every().day.at("18:00").do(fetch_leads_job)
    schedule.every().day.at("20:00").do(performance_job)

    # Run immediately on start
    fetch_leads_job()

    while True:
        schedule.run_pending()
        time.sleep(60)
