"""
LEADS AUTOMATION
- Fetches new leads from Meta Lead Forms
- Logs to Google Sheet
- Sends WhatsApp alert for every new lead
"""

import os
import json
import requests
from datetime import datetime, timedelta

ACCESS_TOKEN     = os.getenv("META_ACCESS_TOKEN")
PAGE_ID          = os.getenv("META_PAGE_ID")
GOOGLE_SHEET_ID  = os.getenv("GOOGLE_SHEET_ID")
WA_API_URL       = os.getenv("WHATSAPP_API_URL")
WA_API_KEY       = os.getenv("WHATSAPP_API_KEY")
WA_ALERT_NUMBER  = os.getenv("WHATSAPP_ALERT_NUMBER", "918111024877")
API_VERSION      = "v19.0"
BASE_URL         = f"https://graph.facebook.com/{API_VERSION}"


def log(msg):
    ts = datetime.now().strftime("%H:%M:%S")
    print(f"[{ts}] {msg}")


def get_lead_forms():
    url = f"{BASE_URL}/{PAGE_ID}/leadgen_forms"
    params = {"access_token": ACCESS_TOKEN, "fields": "id,name,created_time"}
    r = requests.get(url, params=params)
    data = r.json()
    return data.get("data", [])


def get_leads_from_form(form_id, since_hours=24):
    since = int((datetime.now() - timedelta(hours=since_hours)).timestamp())
    url = f"{BASE_URL}/{form_id}/leads"
    params = {
        "access_token": ACCESS_TOKEN,
        "fields": "id,created_time,field_data",
        "filtering": json.dumps([{"field": "time_created", "operator": "GREATER_THAN", "value": since}]),
    }
    r = requests.get(url, params=params)
    data = r.json()
    return data.get("data", [])


def parse_lead(lead):
    result = {
        "lead_id": lead.get("id"),
        "created_time": lead.get("created_time"),
        "name": "",
        "phone": "",
        "property_type": "",
        "budget": "",
    }
    for field in lead.get("field_data", []):
        name = field.get("name", "").lower()
        value = field.get("values", [""])[0]
        if "name" in name:
            result["name"] = value
        elif "phone" in name or "mobile" in name:
            result["phone"] = value
        elif "property" in name or "looking" in name:
            result["property_type"] = value
        elif "budget" in name:
            result["budget"] = value
    return result


def log_to_google_sheet(leads):
    if not GOOGLE_SHEET_ID:
        log("⚠️  Google Sheet ID not set — skipping sheet log")
        return

    try:
        import gspread
        from google.oauth2.service_account import Credentials

        scopes = ["https://spreadsheets.google.com/feeds",
                  "https://www.googleapis.com/auth/drive"]
        creds_file = os.getenv("GOOGLE_CREDENTIALS_FILE", "config/google_credentials.json")
        creds = Credentials.from_service_account_file(creds_file, scopes=scopes)
        client = gspread.authorize(creds)
        sheet = client.open_by_key(GOOGLE_SHEET_ID).sheet1

        # Add header if sheet is empty
        if sheet.row_count == 0 or not sheet.cell(1, 1).value:
            sheet.append_row([
                "Lead ID", "Date", "Time", "Name", "Phone",
                "Property Type", "Budget", "Status", "Follow Up"
            ])

        for lead in leads:
            dt = datetime.fromisoformat(lead["created_time"].replace("Z", "+00:00"))
            ist = dt + timedelta(hours=5, minutes=30)
            sheet.append_row([
                lead["lead_id"],
                ist.strftime("%d/%m/%Y"),
                ist.strftime("%H:%M"),
                lead["name"],
                lead["phone"],
                lead["property_type"],
                lead["budget"],
                "New",
                "",
            ])
        log(f"✅ {len(leads)} leads logged to Google Sheet")

    except Exception as e:
        log(f"❌ Google Sheet error: {e}")


def send_whatsapp_alert(lead):
    """Send WhatsApp notification via Evolution Manager / CallMeBot"""
    if not WA_API_URL:
        log("⚠️  WhatsApp API URL not set — printing alert only")
        print(f"""
🔔 NEW LEAD ALERT!
Name: {lead['name']}
Phone: {lead['phone']}
Looking for: {lead['property_type']}
Budget: {lead['budget']}
Time: {lead['created_time']}
""")
        return

    message = f"""🔔 *NEW LEAD — SmartBuyCart7*

👤 Name: {lead['name']}
📞 Phone: {lead['phone']}
🏠 Looking for: {lead['property_type']}
💰 Budget: {lead['budget']}
🕐 Time: {lead['created_time']}

➡️ Reply on WhatsApp: wa.me/91{lead['phone']}"""

    try:
        # Evolution Manager API format
        payload = {
            "number": WA_ALERT_NUMBER,
            "text": message,
        }
        headers = {"apikey": WA_API_KEY, "Content-Type": "application/json"}
        r = requests.post(f"{WA_API_URL}/message/sendText/smartbuycart7",
                          json=payload, headers=headers)
        if r.status_code == 200:
            log(f"✅ WhatsApp alert sent for lead: {lead['name']}")
        else:
            log(f"⚠️  WhatsApp alert status: {r.status_code} — {r.text}")
    except Exception as e:
        log(f"❌ WhatsApp error: {e}")


def save_leads_locally(leads):
    os.makedirs("logs", exist_ok=True)
    path = "logs/leads.json"
    existing = []
    if os.path.exists(path):
        with open(path) as f:
            existing = json.load(f)

    existing_ids = {l["lead_id"] for l in existing}
    new_leads = [l for l in leads if l["lead_id"] not in existing_ids]
    existing.extend(new_leads)

    with open(path, "w") as f:
        json.dump(existing, f, indent=2, ensure_ascii=False)

    return new_leads


def fetch_and_log_leads(since_hours=24):
    print("\n" + "═"*55)
    print("  📥 FETCHING NEW LEADS")
    print(f"  Last {since_hours} hours | SmartBuyCart7")
    print("═"*55 + "\n")

    forms = get_lead_forms()
    if not forms:
        log("No lead forms found on this page.")
        return

    all_leads = []
    for form in forms:
        log(f"Checking form: {form['name']} ({form['id']})")
        raw_leads = get_leads_from_form(form["id"], since_hours)
        for raw in raw_leads:
            all_leads.append(parse_lead(raw))

    if not all_leads:
        log("No new leads in the last 24 hours.")
        return

    log(f"Found {len(all_leads)} total leads")

    # Save locally and find truly new ones
    new_leads = save_leads_locally(all_leads)
    log(f"New leads (not seen before): {len(new_leads)}")

    if new_leads:
        log_to_google_sheet(new_leads)
        for lead in new_leads:
            send_whatsapp_alert(lead)

    print("\n" + "═"*55)
    print(f"  ✅ Done. {len(new_leads)} new leads processed.")
    print("  📊 Check logs/leads.json for full history")
    print("═"*55 + "\n")
