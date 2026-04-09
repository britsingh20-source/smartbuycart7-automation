"""
META ADS AUTOMATION
Launches 3 campaigns for SmartBuyCart7 Idigarai project
- Campaign 1: Lead Gen Cold (₹180/day)
- Campaign 2: Retargeting (₹80/day)
- Campaign 3: WhatsApp Click (₹40/day)
"""

import os
import json
import requests
from datetime import datetime

ACCESS_TOKEN = os.getenv("META_ACCESS_TOKEN")
AD_ACCOUNT_ID = os.getenv("META_AD_ACCOUNT_ID")  # act_464678014577329
PAGE_ID = os.getenv("META_PAGE_ID")              # 61583886298387
API_VERSION = "v19.0"
BASE_URL = f"https://graph.facebook.com/{API_VERSION}"

BUDGET_COLD      = int(os.getenv("DAILY_BUDGET_COLD", "18000"))    # ₹180/day in paise
BUDGET_RETARGET  = int(os.getenv("DAILY_BUDGET_RETARGET", "8000")) # ₹80/day
BUDGET_WHATSAPP  = int(os.getenv("DAILY_BUDGET_WHATSAPP", "4000")) # ₹40/day

PHONE    = os.getenv("PHONE", "8111024877")
WEBSITE  = os.getenv("WEBSITE", "https://www.coimbatoreveedu.com")
WHATSAPP_LINK = f"https://wa.me/91{PHONE}?text=Hi%2C%20I%20am%20interested%20in%20SmartBuyCart7%20Idigarai%20project"


def api_post(endpoint, payload):
    url = f"{BASE_URL}/{endpoint}"
    payload["access_token"] = ACCESS_TOKEN
    response = requests.post(url, json=payload)
    return response.json()

def api_get(endpoint, params=None):
    url = f"{BASE_URL}/{endpoint}"
    if params is None:
        params = {}
    params["access_token"] = ACCESS_TOKEN
    response = requests.get(url, params=params)
    return response.json()

def log(msg):
    ts = datetime.now().strftime("%H:%M:%S")
    print(f"[{ts}] {msg}")


# ─────────────────────────────────────────────
# CAMPAIGN 1 — LEAD GEN COLD AUDIENCE
# ─────────────────────────────────────────────
def create_campaign_cold():
    log("Creating Campaign 1 — Lead Gen Cold Audience...")
    payload = {
        "name": "SmartBuyCart7 | Idigarai | Lead Gen Cold",
        "objective": "LEAD_GENERATION",
        "status": "PAUSED",  # Set ACTIVE when ready to go live
        "special_ad_categories": ["HOUSING"],
    }
    result = api_post(f"{AD_ACCOUNT_ID}/campaigns", payload)
    if "id" in result:
        log(f"✅ Campaign 1 created — ID: {result['id']}")
        return result["id"]
    else:
        log(f"❌ Campaign 1 failed: {result}")
        return None

def create_adset_cold(campaign_id):
    log("Creating Ad Set — Cold Audience targeting Coimbatore...")
    payload = {
        "name": "Coimbatore 25km | Age 27-52 | Home Buyers",
        "campaign_id": campaign_id,
        "daily_budget": BUDGET_COLD,
        "billing_event": "IMPRESSIONS",
        "optimization_goal": "LEAD_GENERATION",
        "bid_strategy": "LOWEST_COST_WITHOUT_CAP",
        "status": "PAUSED",
        "targeting": {
            "geo_locations": {
                "cities": [
                    {"key": "2256059", "radius": 25, "distance_unit": "kilometer"}
                    # Coimbatore city key
                ]
            },
            "age_min": 27,
            "age_max": 52,
            "locales": [16, 6],  # Tamil, English
            "interests": [
                {"id": "6003375391572", "name": "Real estate"},
                {"id": "6003107902433", "name": "Home ownership"},
                {"id": "6003253230614", "name": "Home buying"},
                {"id": "6003229159381", "name": "Construction"},
            ],
            "behaviors": [
                {"id": "6015559485583", "name": "Likely to move"},
                {"id": "6004854044172", "name": "Facebook financial services users"},
            ],
            "publisher_platforms": ["facebook", "instagram"],
            "facebook_positions": ["feed", "story"],
            "instagram_positions": ["stream", "story", "reels"],
        },
        "start_time": datetime.now().strftime("%Y-%m-%dT%H:%M:%S+0530"),
    }
    result = api_post(f"{AD_ACCOUNT_ID}/adsets", payload)
    if "id" in result:
        log(f"✅ Ad Set (Cold) created — ID: {result['id']}")
        return result["id"]
    else:
        log(f"❌ Ad Set (Cold) failed: {result}")
        return None

def create_lead_form():
    log("Creating Lead Form...")
    payload = {
        "name": "SmartBuyCart7 Idigarai Lead Form",
        "page_id": PAGE_ID,
        "questions": [
            {"type": "FULL_NAME", "label": "உங்கள் பெயர் / Your Name"},
            {"type": "PHONE", "label": "Phone Number"},
            {
                "type": "CUSTOM",
                "label": "என்ன வேண்டும்? / What are you looking for?",
                "key": "property_type",
                "options": [
                    {"value": "plot", "label": "DTCP Plot (Below ₹20L)"},
                    {"value": "villa", "label": "Villa (₹40-60L)"},
                    {"value": "both", "label": "Both — Show me all options"},
                ],
            },
            {
                "type": "CUSTOM",
                "label": "Budget Range?",
                "key": "budget",
                "options": [
                    {"value": "below_20", "label": "Below ₹20 Lakhs"},
                    {"value": "40_60", "label": "₹40 - ₹60 Lakhs"},
                    {"value": "flexible", "label": "Flexible — Best deal matters"},
                ],
            },
        ],
        "privacy_policy": {"url": WEBSITE, "link_text": "Privacy Policy"},
        "thank_you_page": {
            "title": "நன்றி! Thank you!",
            "body": "எங்கள் team 1 மணி நேரத்தில் call பண்ணுவார். Our team will call you within 1 hour.",
            "cta_type": "VIEW_WEBSITE",
            "cta_url": WEBSITE,
        },
        "locale": "en_US",
    }
    result = api_post(f"{PAGE_ID}/leadgen_forms", payload)
    if "id" in result:
        log(f"✅ Lead Form created — ID: {result['id']}")
        return result["id"]
    else:
        log(f"❌ Lead Form failed: {result}")
        return None

def create_ad_creative_lead(form_id):
    log("Creating Ad Creative for Lead Gen...")

    ad_copy_tamil = """🏡 இடிகரையில் DTCP Approved Plots & Villas!

✅ DTCP & Bank Loan Approved — Clear Title
✅ Plots: ₹20 லட்சத்திற்கும் கீழே
✅ Villas: ₹40 லட்சம் முதல்
✅ Gated Community | 40ft Tar Road | EB & Water
✅ Idigarai, Coimbatore — வளரும் பகுதி

📍 SmartBuyCart7 | coimbatoreveedu.com
📞 """ + PHONE + """

"DETAILS" என comment செய்யுங்கள் →
Site plan + Price PDF உடனே அனுப்புகிறோம்! 🏠"""

    payload = {
        "name": "SmartBuyCart7 | Plots & Villas | Tamil | Lead",
        "object_story_spec": {
            "page_id": PAGE_ID,
            "link_data": {
                "message": ad_copy_tamil,
                "link": WEBSITE,
                "call_to_action": {
                    "type": "SIGN_UP",
                    "value": {"lead_gen_form_id": form_id},
                },
                "name": "SmartBuyCart7 — Idigarai Plots & Villas",
                "description": "DTCP Plots below ₹20L | Villas ₹40-60L | Idigarai, Coimbatore",
            },
        },
    }
    result = api_post(f"{AD_ACCOUNT_ID}/adcreatives", payload)
    if "id" in result:
        log(f"✅ Ad Creative created — ID: {result['id']}")
        return result["id"]
    else:
        log(f"❌ Ad Creative failed: {result}")
        return None

def create_ad(adset_id, creative_id, name):
    log(f"Creating Ad: {name}...")
    payload = {
        "name": name,
        "adset_id": adset_id,
        "creative": {"creative_id": creative_id},
        "status": "PAUSED",
    }
    result = api_post(f"{AD_ACCOUNT_ID}/ads", payload)
    if "id" in result:
        log(f"✅ Ad created — ID: {result['id']}")
        return result["id"]
    else:
        log(f"❌ Ad failed: {result}")
        return None


# ─────────────────────────────────────────────
# CAMPAIGN 2 — RETARGETING
# ─────────────────────────────────────────────
def create_campaign_retarget():
    log("Creating Campaign 2 — Retargeting Warm Audience...")
    payload = {
        "name": "SmartBuyCart7 | Idigarai | Retargeting",
        "objective": "LEAD_GENERATION",
        "status": "PAUSED",
        "special_ad_categories": ["HOUSING"],
    }
    result = api_post(f"{AD_ACCOUNT_ID}/campaigns", payload)
    if "id" in result:
        log(f"✅ Campaign 2 created — ID: {result['id']}")
        return result["id"]
    else:
        log(f"❌ Campaign 2 failed: {result}")
        return None

def create_adset_retarget(campaign_id):
    log("Creating Ad Set — Retargeting (Instagram engagers + Video viewers)...")
    payload = {
        "name": "Retarget | Video 50%+ | IG Engagers | Site Visitors",
        "campaign_id": campaign_id,
        "daily_budget": BUDGET_RETARGET,
        "billing_event": "IMPRESSIONS",
        "optimization_goal": "LEAD_GENERATION",
        "bid_strategy": "LOWEST_COST_WITHOUT_CAP",
        "status": "PAUSED",
        "targeting": {
            "geo_locations": {
                "cities": [{"key": "2256059", "radius": 40, "distance_unit": "kilometer"}]
            },
            "age_min": 25,
            "age_max": 55,
            "publisher_platforms": ["facebook", "instagram"],
            "facebook_positions": ["feed", "story"],
            "instagram_positions": ["stream", "story"],
            # Note: Custom audiences (video viewers, IG engagers) must be
            # created manually in Audiences tab and their IDs added here
            # "custom_audiences": [{"id": "YOUR_CUSTOM_AUDIENCE_ID"}],
        },
    }
    result = api_post(f"{AD_ACCOUNT_ID}/adsets", payload)
    if "id" in result:
        log(f"✅ Ad Set (Retarget) created — ID: {result['id']}")
        return result["id"]
    else:
        log(f"❌ Ad Set (Retarget) failed: {result}")
        return None


# ─────────────────────────────────────────────
# CAMPAIGN 3 — WHATSAPP CLICK
# ─────────────────────────────────────────────
def create_campaign_whatsapp():
    log("Creating Campaign 3 — WhatsApp Click Ads...")
    payload = {
        "name": "SmartBuyCart7 | Idigarai | WhatsApp Click",
        "objective": "MESSAGES",
        "status": "PAUSED",
        "special_ad_categories": ["HOUSING"],
    }
    result = api_post(f"{AD_ACCOUNT_ID}/campaigns", payload)
    if "id" in result:
        log(f"✅ Campaign 3 created — ID: {result['id']}")
        return result["id"]
    else:
        log(f"❌ Campaign 3 failed: {result}")
        return None

def create_adset_whatsapp(campaign_id):
    log("Creating Ad Set — WhatsApp Click...")
    payload = {
        "name": "WhatsApp | Coimbatore | Weekend Site Visit",
        "campaign_id": campaign_id,
        "daily_budget": BUDGET_WHATSAPP,
        "billing_event": "IMPRESSIONS",
        "optimization_goal": "CONVERSATIONS",
        "bid_strategy": "LOWEST_COST_WITHOUT_CAP",
        "status": "PAUSED",
        "targeting": {
            "geo_locations": {
                "cities": [{"key": "2256059", "radius": 25, "distance_unit": "kilometer"}]
            },
            "age_min": 27,
            "age_max": 52,
            "publisher_platforms": ["facebook", "instagram"],
            "facebook_positions": ["feed"],
            "instagram_positions": ["stream"],
        },
    }
    result = api_post(f"{AD_ACCOUNT_ID}/adsets", payload)
    if "id" in result:
        log(f"✅ Ad Set (WhatsApp) created — ID: {result['id']}")
        return result["id"]
    else:
        log(f"❌ Ad Set (WhatsApp) failed: {result}")
        return None

def create_ad_creative_whatsapp():
    log("Creating WhatsApp Ad Creative...")
    payload = {
        "name": "SmartBuyCart7 | WhatsApp Click Creative",
        "object_story_spec": {
            "page_id": PAGE_ID,
            "link_data": {
                "message": f"""கோயம்புத்தூரில் வீடு / மனை தேடுகிறீர்களா? 🏡

📍 SmartBuyCart7 | Idigarai, Coimbatore

🔶 Plots below ₹20L | DTCP Approved
🔷 Villas from ₹40L | Bank Loan Ready

Tap "Send Message" — நேரடியாக WhatsApp-ல் பேசலாம்!
📞 {PHONE} | {WEBSITE}""",
                "link": WHATSAPP_LINK,
                "call_to_action": {
                    "type": "WHATSAPP_MESSAGE",
                    "value": {"app_destination": "WHATSAPP"},
                },
                "name": "Chat on WhatsApp for instant details",
                "description": "No spam. Instant reply from our team.",
            },
        },
    }
    result = api_post(f"{AD_ACCOUNT_ID}/adcreatives", payload)
    if "id" in result:
        log(f"✅ WhatsApp Creative created — ID: {result['id']}")
        return result["id"]
    else:
        log(f"❌ WhatsApp Creative failed: {result}")
        return None


# ─────────────────────────────────────────────
# SAVE CAMPAIGN IDs
# ─────────────────────────────────────────────
def save_campaign_ids(ids: dict):
    path = "logs/campaign_ids.json"
    os.makedirs("logs", exist_ok=True)
    existing = {}
    if os.path.exists(path):
        with open(path) as f:
            existing = json.load(f)
    existing.update(ids)
    existing["last_updated"] = datetime.now().isoformat()
    with open(path, "w") as f:
        json.dump(existing, f, indent=2)
    log(f"💾 Campaign IDs saved to {path}")


# ─────────────────────────────────────────────
# MAIN LAUNCHER
# ─────────────────────────────────────────────
def launch_all_campaigns():
    print("\n" + "═"*55)
    print("  🚀 LAUNCHING ALL META AD CAMPAIGNS")
    print("  Budget: ₹300/day | SmartBuyCart7 | Idigarai")
    print("═"*55 + "\n")

    ids = {}

    # ── Campaign 1: Lead Gen Cold ──
    print("\n── CAMPAIGN 1: Lead Gen Cold (₹180/day) ──")
    c1 = create_campaign_cold()
    if c1:
        form_id = create_lead_form()
        adset1 = create_adset_cold(c1)
        if adset1 and form_id:
            creative1 = create_ad_creative_lead(form_id)
            if creative1:
                ad1 = create_ad(adset1, creative1, "SmartBuyCart7 | Tamil | Lead Gen")
                ids["campaign_cold_id"] = c1
                ids["adset_cold_id"] = adset1
                ids["lead_form_id"] = form_id
                ids["ad_cold_id"] = ad1

    # ── Campaign 2: Retargeting ──
    print("\n── CAMPAIGN 2: Retargeting (₹80/day) ──")
    c2 = create_campaign_retarget()
    if c2:
        adset2 = create_adset_retarget(c2)
        if adset2:
            ids["campaign_retarget_id"] = c2
            ids["adset_retarget_id"] = adset2
            log("⚠️  Add custom audiences manually in Ads Manager → Audiences")
            log("   (Video viewers 50%+, Instagram engagers, Website visitors)")

    # ── Campaign 3: WhatsApp ──
    print("\n── CAMPAIGN 3: WhatsApp Click (₹40/day) ──")
    c3 = create_campaign_whatsapp()
    if c3:
        adset3 = create_adset_whatsapp(c3)
        if adset3:
            creative3 = create_ad_creative_whatsapp()
            if creative3:
                ad3 = create_ad(adset3, creative3, "SmartBuyCart7 | WhatsApp Click")
                ids["campaign_whatsapp_id"] = c3
                ids["adset_whatsapp_id"] = adset3
                ids["ad_whatsapp_id"] = ad3

    save_campaign_ids(ids)

    print("\n" + "═"*55)
    print("  ✅ ALL CAMPAIGNS CREATED IN PAUSED STATE")
    print("  Go to Ads Manager to review and set ACTIVE")
    print(f"  🔗 https://adsmanager.facebook.com")
    print("═"*55 + "\n")

    print("⚠️  NEXT STEPS:")
    print("  1. Go to Ads Manager and upload your video to Campaign 1")
    print("  2. Create custom audiences (Retargeting) in Audiences tab")
    print("  3. Review all 3 campaigns and set status to ACTIVE")
    print("  4. Run 'python run.py --mode leads' daily to fetch new leads\n")


def pause_all_campaigns():
    log("Loading campaign IDs...")
    path = "logs/campaign_ids.json"
    if not os.path.exists(path):
        log("❌ No campaign IDs found. Run launch first.")
        return
    with open(path) as f:
        ids = json.load(f)

    campaign_keys = ["campaign_cold_id", "campaign_retarget_id", "campaign_whatsapp_id"]
    for key in campaign_keys:
        cid = ids.get(key)
        if cid:
            result = api_post(f"{cid}", {"status": "PAUSED"})
            log(f"⏸ Paused {key}: {cid}")

    log("✅ All campaigns paused.")
