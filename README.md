🕷️ Justdial Store & Product Scraper API

A production-style web scraping and automation system built using Python, Playwright, and FastAPI that extracts store and product data from Justdial and exposes it through REST APIs with Excel export capability.

This project demonstrates advanced browser automation, dynamic content handling, API integration, and real-time data delivery — designed following modern automation engineering practices.


🚀 Project Overview
The Justdial Scraper API automates the extraction of business listings and their associated products from Justdial search results.

The system launches a real browser session where users perform a manual search once, after which automated scraping continues in the background. Extracted data is stored in memory and exported into structured Excel reports while also being accessible via API endpoints.

• The project simulates a real-world automation pipeline combining:
Dynamic web scraping
Anti-popup handling
Automated navigation across multiple pages
Product-level data extraction
REST API exposure
Data export automation


🎯 Key Features
✅ Automated scraping using Playwright (Chromium + real Chrome channel)
✅ Handles dynamic UI elements, login popups, and overlays automatically
✅ Multi-page navigation across store listings
✅ Product extraction from individual business pages
✅ Background scraping using threading
✅ REST API endpoints for triggering and monitoring scraping
✅ Excel export with structured datasets
✅ Clean data parsing and HTML removal
✅ Scalable FastAPI backend architecture


🏗️ System Architecture
User → FastAPI Endpoint → Background Scraper Thread
                         ↓
                 Playwright Browser Automation
                         ↓
              Store & Product Data Extraction
                         ↓
         In-Memory Storage + Excel Generation
                         ↓
           API Response / File Download


🧰 Tech Stack
Category	Technology
Language	Python
Web Framework	FastAPI
Automation	Playwright
Data Processing	Pandas
API Validation	Pydantic
Concurrency	Python Threading
Export Format	Excel (xlsxwriter)


⚙️ API Endpoints
▶️ Start Scraping
POST /scrape?limit=50

Starts the scraping process in a background thread.
Example:
POST /scrape?limit=30


🧠 Advanced Automation Techniques Used
DOM mutation handling
Popup & overlay auto-removal via injected scripts
Dynamic lazy-loading scrolling
XPath-based navigation
Background task execution
Data normalization & HTML cleanup
Real-browser automation to reduce bot detection


▶️ Installation & Setup
git clone https://github.com/yourusername/justdial-scraper-api.git
cd justdial-scraper-api

Install dependencies:
pip install -r requirements.txt

Install Playwright browsers:
playwright install

Run API server:
uvicorn app.main:app --reload
