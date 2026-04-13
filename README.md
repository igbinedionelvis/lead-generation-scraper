# Roofer Lead Scraper 🚀

A Python-based lead generation tool that extracts roofing company data from Google Maps and organizes it into clean, usable datasets for outreach and marketing.

---

## 🔥 What This Project Does

This tool helps generate **high-quality B2B leads** by:

- Scraping roofing companies from Google Maps
- Extracting key business data:
  - Name
  - Phone number
  - Website
  - Google Maps link
- Exporting results into structured CSV files
- Combining multiple datasets into one clean file
- Removing duplicate entries automatically

---

## 💼 Why This Matters

Local service businesses (like roofing companies) rely heavily on leads.

This tool allows you to:

- Build targeted lead lists fast
- Save hours of manual research
- Scale outreach campaigns
- Support marketing and sales efforts

---

## ⚙️ Features

- ✅ Google Maps scraping (Playwright automation)
- ✅ Multi-keyword scraping support
- ✅ CSV export system
- ✅ Data combiner with deduplication
- ✅ Scalable pipeline for multiple cities & services

---

## 🛠 Tech Stack

- Python
- Playwright
- CSV / Data Processing

---

## 🚀 How to Run

### 1. Install dependencies
```bash
pip install -r requirements.txt
playwright install
 
python main.py --keyword "residential roofing" --location "Boston"   # scrape leads

python combiner_run.py   # combine leads

---

## 📊 Sample Output

| Name | Phone | Website |
|------|------|--------|
| ABC Roofing | (123) 456-7890 | abcroofing.com |
| XYZ Roof Co | (987) 654-3210 | xyzroof.com |

---

⚠️ Disclaimer

This project is for educational and research purposes. Users should ensure compliance with website terms of service.

---

👤 Author

Elvis Igbinedion

Built as part of a practical lead generation and automation system using Python.