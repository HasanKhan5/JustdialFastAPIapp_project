import time
import pandas as pd
from playwright.sync_api import sync_playwright
from app.utils import remove_html

# 🔥 GLOBAL DATA (for FastAPI viewing)
STORES_DATA = []
PRODUCTS_DATA = []

def run_scraper(limit: int = 50):
    global STORES_DATA, PRODUCTS_DATA

    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=False,
            channel="chrome",
            args=[
                "--start-maximized",
                "--disable-blink-features=AutomationControlled"
            ]
        )

        context = browser.new_context(viewport=None)

        context.add_init_script("""
        (() => {
            const kill = () => {
                document.querySelectorAll(
                    '#loginPop, [id*="login"], [class*="login"], [class*="popup"], [class*="modal"]'
                ).forEach(el => el.remove());

                document.querySelectorAll(
                    '[class*="overlay"], [class*="backdrop"], [class*="mask"]'
                ).forEach(el => el.remove());

                document.body.style.overflow = 'auto';
                document.documentElement.style.overflow = 'auto';
                document.body.style.pointerEvents = 'auto';
            };
            kill();
            setInterval(kill, 200);
            document.addEventListener('click', kill, true);
        })();
        """)

        page = context.new_page()
        page.goto("https://www.justdial.com/", timeout=60000)

        page.wait_for_function("""
            () => {
                if (window.location.href.toLowerCase().includes("search")) return true;
                const el = document.querySelector('input[placeholder*="Search"]');
                return el && el.value.trim() !== "";
            }
        """, timeout=300000)

        page.wait_for_timeout(5000)

        # ---------------- SCROLL LIST ---------------- #
        cards_xpath = '//*[@class="jsx-da112b0f0664a117 resultbox "]'
        for i in range(1, 200):
            try:
                page.locator(f'({cards_xpath})[{i}]').scroll_into_view_if_needed()
            except:
                break

        elements = page.locator(cards_xpath).all()[:limit]

        data = []
        for el in elements:
            html = el.inner_html()

            title = remove_html(html.partition('<h3')[2].partition('</h3>')[0])
            address = remove_html(html.partition('locatcity')[2].partition('</div>')[0])
            phone = remove_html(html.partition('callNowAnchor"></span>')[2].partition('</span>')[0])

            link = html.partition('<a href="')[2].partition('"')[0]
            if link.startswith("/"):
                link = "https://www.justdial.com" + link

            data.append({
                "store_link": link,
                "Name": title,
                "Address": address,
                "Phone": phone
            })

        stores_rows = []
        products_rows = []

        # ---------------- VISIT STORES ---------------- #
        for store_id, store in enumerate(data[:limit], start=1):
            try:
                page.goto(store["store_link"], timeout=60000)
                page.wait_for_timeout(3000)

                # ✅ CLICK PRODUCTS TAB
                try:
                    page.locator('//*[@aria-label="Go to Products"]').click(timeout=5000)
                    page.wait_for_timeout(3000)
                except:
                    pass

                stores_rows.append({
                    "Store ID": store_id,
                    "Store Name": store["Name"],
                    "Store Address": store["Address"],
                    "Store Phone": store["Phone"],
                    "Store Link": store["store_link"],
                })

                # ✅ CLICK VIEW ALL
                try:
                    page.evaluate("""
                        const el = document.evaluate(
                            '//*[@id="popular_product"]/div/div[1]/a',
                            document,
                            null,
                            XPathResult.FIRST_ORDERED_NODE_TYPE,
                            null
                        ).singleNodeValue;
                        if (el) el.click();
                    """)
                    page.wait_for_timeout(3000)
                except:
                    pass

                # ---------------- SCROLL PRODUCTS ---------------- #
                try:
                    cards_xpath = '//*[@class="products_slide"]'
                    prev = 0
                    while True:
                        els = page.locator(cards_xpath)
                        count = els.count()
                        if count > 0:
                            els.nth(count - 1).scroll_into_view_if_needed()
                        page.wait_for_timeout(1500)
                        if count == prev:
                            break
                        prev = count
                except:
                    pass

                # ---------------- COLLECT PRODUCTS ---------------- #
                products = page.locator('//*[@class="products_slide carousel_item"]').all()
                if not products:
                    products = page.locator('//*[@class="products_slide"]').all()
                if not products:
                    products = page.locator('//*[@class="jdproduct__item"]').all()

                for p in products:
                    html = p.inner_html()

                    name = remove_html(html.partition('aria-label="')[2].partition('"')[0])
                    link = html.partition('href="/')[2].partition('"')[0]
                    product_link = "https://www.justdial.com/" + link

                    if not name:
                        name = remove_html(html.partition('alt="')[2].partition('"')[0])

                    products_rows.append({
                        "Store ID": store_id,
                        "Product Name": name,
                        "Product Link": product_link
                    })

            except Exception as e:
                print(f"❌ Skipped store: {store['Name']} | {e}")
                continue

        STORES_DATA = stores_rows
        PRODUCTS_DATA = products_rows

        with pd.ExcelWriter("justdial_store_products.xlsx", engine="xlsxwriter") as writer:
            pd.DataFrame(stores_rows).to_excel(writer, sheet_name="Stores", index=False)
            pd.DataFrame(products_rows).to_excel(writer, sheet_name="Products", index=False)

        browser.close()
