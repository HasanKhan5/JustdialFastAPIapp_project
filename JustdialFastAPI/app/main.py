import threading
from fastapi import FastAPI
from fastapi.responses import FileResponse
from app.scraper import run_scraper, STORES_DATA, PRODUCTS_DATA

app = FastAPI(title="Justdial Scraper API")

# ---------------- START SCRAPER ---------------- #
@app.post("/scrape")
def start_scrape(limit: int = 50):
    """
    Start scraping Justdial
    Example:
    POST /scrape?limit=30
    """
    threading.Thread(target=run_scraper, args=(limit,)).start()
    return {
        "status": "started",
        "limit": limit,
        "message": "Browser opened. Do manual search, scraping continues automatically."
    }

# ---------------- VIEW DATA ---------------- #
@app.get("/data")
def view_data():
    """
    View scraped data as JSON
    """
    return {
        "stores": STORES_DATA,
        "products": PRODUCTS_DATA
    }

# ---------------- DOWNLOAD EXCEL ---------------- #
@app.get("/download")
def download_excel():
    """
    Download Excel file
    """
    return FileResponse(
        "justdial_store_products.xlsx",
        filename="justdial_store_products.xlsx"
    )
