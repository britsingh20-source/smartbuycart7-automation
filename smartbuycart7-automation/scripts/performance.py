"""
PERFORMANCE CHECKER
Fetches campaign spend, leads, CPL from Meta API
"""

import os
import json
import requests
from datetime import datetime, timedelta

ACCESS_TOKEN  = os.getenv("META_ACCESS_TOKEN")
AD_ACCOUNT_ID = os.getenv("META_AD_ACCOUNT_ID")
API_VERSION   = "v19.0"
BASE_URL      = f"https://graph.facebook.com/{API_VERSION}"


def log(msg):
    ts = datetime.now().strftime("%H:%M:%S")
    print(f"[{ts}] {msg}")


def get_campaign_insights(campaign_id, days=7):
    since = (datetime.now() - timedelta(days=days)).strftime("%Y-%m-%d")
    until = datetime.now().strftime("%Y-%m-%d")
    url = f"{BASE_URL}/{campaign_id}/insights"
    params = {
        "access_token": ACCESS_TOKEN,
        "fields": "campaign_name,spend,impressions,reach,clicks,actions,cost_per_action_type",
        "time_range": json.dumps({"since": since, "until": until}),
        "level": "campaign",
    }
    r = requests.get(url, params=params)
    return r.json().get("data", [])


def get_all_campaigns():
    url = f"{BASE_URL}/{AD_ACCOUNT_ID}/campaigns"
    params = {
        "access_token": ACCESS_TOKEN,
        "fields": "id,name,status,objective",
        "filtering": json.dumps([{"field": "name", "operator": "CONTAIN", "value": "SmartBuyCart7"}]),
    }
    r = requests.get(url, params=params)
    return r.json().get("data", [])


def extract_leads_count(actions):
    if not actions:
        return 0
    for action in actions:
        if action.get("action_type") == "lead":
            return int(action.get("value", 0))
    return 0


def extract_cpl(cost_per_action):
    if not cost_per_action:
        return 0
    for action in cost_per_action:
        if action.get("action_type") == "lead":
            return float(action.get("value", 0))
    return 0


def check_performance(days=7):
    print("\n" + "═"*60)
    print(f"  📊 CAMPAIGN PERFORMANCE — Last {days} Days")
    print(f"  SmartBuyCart7 | {datetime.now().strftime('%d/%m/%Y %H:%M')}")
    print("═"*60 + "\n")

    campaigns = get_all_campaigns()

    if not campaigns:
        log("No SmartBuyCart7 campaigns found. Launch campaigns first.")
        return

    total_spend = 0
    total_leads = 0

    for campaign in campaigns:
        cid = campaign["id"]
        name = campaign["name"]
        status = campaign["status"]

        insights = get_campaign_insights(cid, days)

        if not insights:
            print(f"  📌 {name}")
            print(f"     Status: {status} | No data yet (campaign may be new)\n")
            continue

        data = insights[0]
        spend     = float(data.get("spend", 0))
        impressions = int(data.get("impressions", 0))
        reach     = int(data.get("reach", 0))
        clicks    = int(data.get("clicks", 0))
        leads     = extract_leads_count(data.get("actions", []))
        cpl       = extract_cpl(data.get("cost_per_action_type", []))
        ctr       = (clicks / impressions * 100) if impressions > 0 else 0

        total_spend += spend
        total_leads += leads

        status_icon = "🟢" if status == "ACTIVE" else "⏸"
        print(f"  {status_icon} {name}")
        print(f"     Status     : {status}")
        print(f"     Spend      : ₹{spend:,.0f}")
        print(f"     Impressions: {impressions:,}")
        print(f"     Reach      : {reach:,}")
        print(f"     Clicks     : {clicks:,} (CTR: {ctr:.2f}%)")
        print(f"     Leads      : {leads}")
        print(f"     CPL        : ₹{cpl:,.0f}" if cpl > 0 else "     CPL        : N/A (no leads yet)")
        print()

    print("─"*60)
    print(f"  TOTAL SPEND  : ₹{total_spend:,.0f}")
    print(f"  TOTAL LEADS  : {total_leads}")
    if total_leads > 0:
        avg_cpl = total_spend / total_leads
        print(f"  AVG CPL      : ₹{avg_cpl:,.0f}")
        if avg_cpl < 150:
            print(f"  STATUS       : 🟢 Excellent — CPL below ₹150")
        elif avg_cpl < 250:
            print(f"  STATUS       : 🟡 Good — CPL within range")
        else:
            print(f"  STATUS       : 🔴 Optimise needed — CPL too high")
    print("═"*60 + "\n")

    # Save report
    os.makedirs("logs", exist_ok=True)
    report = {
        "date": datetime.now().isoformat(),
        "days": days,
        "total_spend": total_spend,
        "total_leads": total_leads,
        "avg_cpl": total_spend / total_leads if total_leads > 0 else 0,
    }
    path = "logs/performance_history.json"
    history = []
    if os.path.exists(path):
        with open(path) as f:
            history = json.load(f)
    history.append(report)
    with open(path, "w") as f:
        json.dump(history, f, indent=2)
    log(f"Report saved to logs/performance_history.json")
