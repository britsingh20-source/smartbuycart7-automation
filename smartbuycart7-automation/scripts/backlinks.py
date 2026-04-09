"""
BACKLINK AUTOMATION
Submits SmartBuyCart7 Idigarai project to property portals
Uses Selenium for browser automation
"""

import os
import time
import json
from datetime import datetime

PHONE   = os.getenv("PHONE", "8111024877")
WEBSITE = os.getenv("WEBSITE", "https://www.coimbatoreveedu.com")

PROJECT = {
    "name": "SmartBuyCart7",
    "builder": "Coimbatore Veedu Builders",
    "location": "Idigarai, Coimbatore, Tamil Nadu",
    "city": "Coimbatore",
    "area": "Idigarai",
    "pincode": "641014",
    "phone": PHONE,
    "email": os.getenv("ACRES99_EMAIL", ""),
    "website": WEBSITE,
    "description": """SmartBuyCart7 is a premium residential project by Coimbatore Veedu Builders 
located in Idigarai, Coimbatore. We offer DTCP approved plots below ₹20 Lakhs and 
independent villas from ₹40 Lakhs. Gated community with 40ft tar road, EB connection, 
drinking water, underground drainage, and compound wall. Bank loan approved. 
Clear title. DTCP approved. Call 8111024877 for site visit.""",
    "plot_price": "Below ₹20 Lakhs",
    "villa_price": "₹40 - ₹60 Lakhs",
    "amenities": [
        "DTCP Approved", "Gated Community", "40ft Tar Road",
        "EB Connection", "Drinking Water", "Underground Drainage",
        "Compound Wall", "Street Lights", "Bank Loan Available",
        "Clear Title", "Vastu Compliant"
    ],
}

PORTALS = [
    {
        "name": "99acres",
        "url": "https://www.99acres.com/post-property-free.html",
        "da": 83,
        "email_env": "ACRES99_EMAIL",
        "pass_env": "ACRES99_PASSWORD",
    },
    {
        "name": "MagicBricks",
        "url": "https://www.magicbricks.com/post-property",
        "da": 79,
        "email_env": "MAGICBRICKS_EMAIL",
        "pass_env": "MAGICBRICKS_PASSWORD",
    },
    {
        "name": "Housing.com",
        "url": "https://housing.com/post-your-property",
        "da": 75,
        "email_env": "HOUSING_EMAIL",
        "pass_env": "HOUSING_PASSWORD",
    },
    {
        "name": "NoBroker",
        "url": "https://www.nobroker.in/post-property",
        "da": 72,
        "email_env": "NOBROKER_EMAIL",
        "pass_env": "NOBROKER_PASSWORD",
    },
    {
        "name": "OLX",
        "url": "https://www.olx.in/item/create",
        "da": 66,
        "email_env": "OLX_EMAIL",
        "pass_env": "OLX_PASSWORD",
    },
]


def log(msg):
    ts = datetime.now().strftime("%H:%M:%S")
    print(f"[{ts}] {msg}")


def get_driver():
    try:
        from selenium import webdriver
        from selenium.webdriver.chrome.options import Options
        from selenium.webdriver.chrome.service import Service

        options = Options()
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--window-size=1280,900")
        # Remove headless for debugging — add back for server
        # options.add_argument("--headless")

        driver = webdriver.Chrome(options=options)
        driver.implicitly_wait(10)
        return driver
    except Exception as e:
        log(f"❌ Chrome driver error: {e}")
        log("   Install: pip install selenium && apt install chromium-chromedriver")
        return None


def save_submission_log(portal_name, status, notes=""):
    os.makedirs("logs", exist_ok=True)
    path = "logs/backlink_submissions.json"
    existing = []
    if os.path.exists(path):
        with open(path) as f:
            existing = json.load(f)

    existing.append({
        "portal": portal_name,
        "status": status,
        "notes": notes,
        "timestamp": datetime.now().isoformat(),
    })
    with open(path, "w") as f:
        json.dump(existing, f, indent=2)


def submit_99acres(driver):
    log("Opening 99acres...")
    try:
        driver.get("https://www.99acres.com/post-property-free.html")
        time.sleep(3)
        log("✅ 99acres opened — MANUAL STEP NEEDED")
        log("   Login with your credentials and fill the form")
        log("   Project details saved to: logs/project_details.txt")
        save_submission_log("99acres", "manual_required",
                            "Opened browser — login and submit manually")
    except Exception as e:
        log(f"❌ 99acres error: {e}")
        save_submission_log("99acres", "error", str(e))


def print_manual_submission_guide():
    """Print all details needed for manual portal submission"""
    print("\n" + "═"*60)
    print("  📋 PROJECT DETAILS FOR PORTAL SUBMISSION")
    print("  Copy-paste these into each portal")
    print("═"*60)
    print(f"""
Project Name    : {PROJECT['name']}
Builder Name    : {PROJECT['builder']}
Location        : {PROJECT['location']}
City            : {PROJECT['city']}
Area/Locality   : {PROJECT['area']}
Pincode         : {PROJECT['pincode']}
Phone           : {PROJECT['phone']}
Website         : {PROJECT['website']}

Property Types  :
  • DTCP Approved Plots — {PROJECT['plot_price']}
  • Independent Villas  — {PROJECT['villa_price']}

Description (paste this):
{PROJECT['description']}

Amenities:
{chr(10).join('  • ' + a for a in PROJECT['amenities'])}

Portals to Submit (in priority order):
""")
    for i, p in enumerate(PORTALS, 1):
        creds_note = ""
        email = os.getenv(p["email_env"])
        if email:
            creds_note = f" | Login: {email}"
        print(f"  {i}. {p['name']} (DA {p['da']}) — {p['url']}{creds_note}")

    print(f"""
YouTube Video Title:
  DTCP Plots & Villas in Idigarai Coimbatore | Below ₹20L | SmartBuyCart7 | {PHONE}

Google My Business:
  Business Name: SmartBuyCart7 | Coimbatore Veedu Builders
  Category: Real Estate Developer
  Service Area: Idigarai, Coimbatore
  Setup: https://business.google.com

Quora Answer — search this and answer:
  "Best areas to buy plots in Coimbatore"
  "Which is the best locality in Coimbatore for investment?"
""")
    print("═"*60 + "\n")


def save_project_details():
    os.makedirs("logs", exist_ok=True)
    with open("logs/project_details.txt", "w") as f:
        f.write(f"""SMARTBUYCART7 — PROJECT DETAILS FOR PORTAL SUBMISSION
Generated: {datetime.now().strftime('%d/%m/%Y %H:%M')}

Project Name   : {PROJECT['name']}
Builder        : {PROJECT['builder']}
Location       : {PROJECT['location']}
Phone          : {PROJECT['phone']}
Website        : {PROJECT['website']}

PLOTS          : {PROJECT['plot_price']}
VILLAS         : {PROJECT['villa_price']}

DESCRIPTION:
{PROJECT['description']}

AMENITIES:
{chr(10).join('• ' + a for a in PROJECT['amenities'])}

PORTALS TO SUBMIT:
""")
        for p in PORTALS:
            f.write(f"• {p['name']} (DA {p['da']}): {p['url']}\n")


def open_all_portals_in_browser():
    """Open all portal submission URLs in browser tabs"""
    import webbrowser
    log("Opening all portal submission pages in browser...")
    time.sleep(1)
    for portal in PORTALS:
        log(f"  Opening {portal['name']}...")
        webbrowser.open_new_tab(portal["url"])
        time.sleep(1.5)
    log("✅ All portals opened. Submit using details from logs/project_details.txt")


def submit_all_portals():
    print("\n" + "═"*55)
    print("  📋 BACKLINK SUBMISSION — ALL PORTALS")
    print("  SmartBuyCart7 | Idigarai, Coimbatore")
    print("═"*55)

    # Save project details
    save_project_details()
    log("✅ Project details saved to logs/project_details.txt")

    # Print manual guide
    print_manual_submission_guide()

    # Ask if they want to open browser
    print("Options:")
    print("  [1] Open all portal pages in browser (you fill the forms)")
    print("  [2] Just show the details (submit manually later)")
    choice = input("\nChoose (1 or 2): ").strip()

    if choice == "1":
        open_all_portals_in_browser()

    print("\n" + "═"*55)
    print("  ✅ Submission guide complete")
    print("  📄 Full details: logs/project_details.txt")
    print("  📊 Track submissions: logs/backlink_submissions.json")
    print("═"*55 + "\n")

    print("⚠️  IMPORTANT — After submitting each portal:")
    print("  1. Each listing gives you 1 high-DA backlink to coimbatoreveedu.com")
    print("  2. Upload your video on Housing.com (4x more views)")
    print("  3. Complete Google My Business setup separately")
    print("  4. Post a Quora answer linking to your site\n")
