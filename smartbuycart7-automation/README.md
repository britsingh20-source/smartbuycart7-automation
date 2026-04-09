# SmartBuyCart7 — Lead Generation Automation
**Idigarai, Coimbatore | DTCP Plots & Villas**

One-click system to launch Meta Ads, submit backlinks, fetch leads to Google Sheet, and send WhatsApp alerts.

---

## 🚀 Quick Start

```bash
# 1. Clone the repo
git clone https://github.com/YOUR_USERNAME/smartbuycart7-automation.git
cd smartbuycart7-automation

# 2. Install dependencies
pip install -r requirements.txt

# 3. Set up environment variables
cp .env.example .env
# Edit .env with your credentials (see Setup section below)

# 4. Run
python run.py
```

---

## 📋 Menu Options

```
[1] 🚀 Launch ALL Meta Ad Campaigns (₹300/day)
[2] 📋 Submit Backlinks to ALL Property Portals
[3] 🔄 Full Run — Ads + Backlinks together
[4] 📊 Check Campaign Performance
[5] 📥 Fetch New Leads → Google Sheet + WhatsApp Alert
[6] ⏸  Pause All Campaigns
```

Or run directly:
```bash
python run.py --mode ads         # Launch ads only
python run.py --mode backlinks   # Submit portals only
python run.py --mode leads       # Fetch leads only
python run.py --mode performance # Check performance
python run.py --mode all         # Everything
```

---

## ⚙️ Setup — Fill your .env file

```env
# META CREDENTIALS
META_APP_ID=853240470409579
META_APP_SECRET=your_app_secret
META_ACCESS_TOKEN=your_access_token
META_AD_ACCOUNT_ID=act_464678014577329
META_PAGE_ID=61583886298387

# BUDGET (in paise — 18000 = ₹180)
DAILY_BUDGET_COLD=18000      # Campaign 1 — ₹180/day
DAILY_BUDGET_RETARGET=8000   # Campaign 2 — ₹80/day
DAILY_BUDGET_WHATSAPP=4000   # Campaign 3 — ₹40/day

# WHATSAPP ALERTS (Evolution Manager)
WHATSAPP_API_URL=http://your-easypanel-url:8080
WHATSAPP_API_KEY=your_evolution_api_key
WHATSAPP_ALERT_NUMBER=918111024877

# GOOGLE SHEETS
GOOGLE_SHEET_ID=your_sheet_id_from_url
GOOGLE_CREDENTIALS_FILE=config/google_credentials.json

# PORTAL CREDENTIALS (for backlink submission)
ACRES99_EMAIL=your@email.com
ACRES99_PASSWORD=yourpassword
MAGICBRICKS_EMAIL=your@email.com
MAGICBRICKS_PASSWORD=yourpassword
```

---

## 📊 Campaign Structure

| Campaign | Budget | Objective | Audience |
|----------|--------|-----------|----------|
| Lead Gen Cold | ₹180/day | Lead Generation | Coimbatore 25km, Age 27-52 |
| Retargeting | ₹80/day | Lead Generation | Video viewers, IG engagers |
| WhatsApp Click | ₹40/day | Messages | Coimbatore 25km |
| **Total** | **₹300/day** | | |

Expected: **45–70 leads/month** at ₹130–200 CPL

---

## 📥 Google Sheets Setup

1. Go to [Google Cloud Console](https://console.cloud.google.com)
2. Create a project → Enable Google Sheets API + Google Drive API
3. Create a Service Account → Download JSON key
4. Save the JSON file as `config/google_credentials.json`
5. Create a new Google Sheet → Copy the Sheet ID from the URL
6. Share the sheet with the service account email

---

## 🤖 Auto-Scheduler (EasyPanel)

Run on your EasyPanel server to automatically fetch leads twice daily:

```bash
python scheduler.py
```

Fetches leads at **9:00 AM** and **6:00 PM** IST every day.
Performance report at **8:00 PM** IST.

---

## 📁 Project Structure

```
smartbuycart7-automation/
├── run.py                    # Main entry — one click run
├── scheduler.py              # Auto daily lead fetching
├── requirements.txt
├── .env.example              # Copy to .env
├── .gitignore
├── scripts/
│   ├── meta_ads.py           # Launch/pause Meta campaigns
│   ├── leads.py              # Fetch leads → Sheet + WhatsApp
│   ├── backlinks.py          # Portal submission guide
│   └── performance.py        # Campaign metrics
├── config/
│   └── google_credentials.json  # (not committed — add manually)
└── logs/
    ├── campaign_ids.json     # Saved campaign IDs
    ├── leads.json            # All leads history
    ├── backlink_submissions.json
    └── performance_history.json
```

---

## 🔒 Security

- Never commit `.env` or `config/google_credentials.json` to GitHub
- Both are in `.gitignore`
- Store secrets in GitHub Secrets if using GitHub Actions

---

## 📞 Project Details

- **Project:** SmartBuyCart7
- **Builder:** Coimbatore Veedu Builders
- **Location:** Idigarai, Coimbatore
- **Plots:** DTCP Approved | Below ₹20 Lakhs
- **Villas:** Independent & Gated | ₹40–60 Lakhs
- **Contact:** 8111024877
- **Website:** coimbatoreveedu.com
- **Instagram:** @smartbuycart7
