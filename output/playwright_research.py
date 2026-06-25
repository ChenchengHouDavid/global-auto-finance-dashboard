#!/usr/bin/env python3
"""Playwright-based research for auto finance data. Visible browser for monitoring."""
import json, os, time, re
from playwright.sync_api import sync_playwright

OUTPUT_DIR = "/Users/zhouzhou/research/playwright_results"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# tracedataresearch.com country slugs
TRACEDATA_COUNTRIES = {
    "germany": "germany",
    "united_kingdom": "united-kingdom",
    "france": "france",
    "netherlands": "netherlands",
    "italy": "italy",
    "spain": "spain",
    "norway": "norway",
    "sweden": "sweden",
    "denmark": "denmark",
    "finland": "finland",
    "poland": "poland",
    "czechia": "czech-republic",
    "hungary": "hungary",
    "romania": "romania",
    "australia": "australia",
    "new_zealand": "new-zealand",
    "south_korea": "south-korea",
    "singapore": "singapore",
    "israel": "israel",
    "philippines": "philippines",
    "malaysia": "malaysia",
    "thailand": "thailand",
    "indonesia": "indonesia",
    "uae": "united-arab-emirates",
}

def extract_report_data(page, country_slug):
    """Extract data from tracedataresearch.com report page."""
    url = f"https://www.tracedataresearch.com/industry-report/{country_slug}-auto-finance-market"
    try:
        page.goto(url, wait_until="domcontentloaded", timeout=20000)
        time.sleep(3)

        text = page.inner_text("body")

        # Extract key sections
        data = {
            "url": url,
            "page_text": text[:10000],  # First 10k chars
            "title": "",
            "market_size": "",
            "key_players": [],
            "segments": [],
        }

        # Try to get title
        title_el = page.query_selector("h1")
        if title_el:
            data["title"] = title_el.inner_text()

        # Look for market data tables
        tables = page.query_selector_all("table")
        for i, table in enumerate(tables[:5]):
            rows = table.query_selector_all("tr")
            table_data = []
            for row in rows:
                cells = row.query_selector_all("td, th")
                table_data.append([c.inner_text().strip() for c in cells])
            if table_data:
                data[f"table_{i}"] = table_data

        # Look for key player mentions
        for keyword in ["bank", "financial", "lender", "player", "company"]:
            if keyword.lower() in text.lower():
                # Find surrounding context
                idx = text.lower().find(keyword.lower())
                context = text[max(0,idx-100):idx+200]
                data["key_players"].append(context.strip())

        return data
    except Exception as e:
        return {"error": str(e), "url": url}

def search_bing(page, query):
    """Search Bing for additional data."""
    try:
        page.goto(f"https://www.bing.com/search?q={query}", wait_until="domcontentloaded", timeout=15000)
        time.sleep(2)

        results = []
        for el in page.query_selector_all("li.b_algo"):
            title_el = el.query_selector("h2 a")
            snippet_el = el.query_selector("div.b_caption p")
            if title_el:
                results.append({
                    "title": title_el.inner_text(),
                    "url": title_el.get_attribute("href"),
                    "snippet": snippet_el.inner_text() if snippet_el else ""
                })
        return results[:5]
    except Exception as e:
        return [{"error": str(e)}]

def main():
    with sync_playwright() as p:
        # Launch visible browser
        browser = p.chromium.launch(headless=False, slow_mo=200)
        context = browser.new_context(viewport={"width": 1280, "height": 900})
        page = context.new_page()

        all_results = {}

        for country_id, country_slug in TRACEDATA_COUNTRIES.items():
            print(f"\n{'='*60}")
            print(f"Researching: {country_id}")
            print(f"{'='*60}")

            # 1. Get tracedataresearch report
            report_data = extract_report_data(page, country_slug)

            # 2. Search Bing for additional data
            bing_query = f"{country_id} auto finance top banks market share 2025"
            bing_results = search_bing(page, bing_query)

            # 3. Search for insurance data
            ins_query = f"{country_id} motor insurance top companies market share 2025"
            ins_results = search_bing(page, ins_query)

            all_results[country_id] = {
                "tracedata": report_data,
                "bing_finance": bing_results,
                "bing_insurance": ins_results,
            }

            # Save individual results
            outfile = os.path.join(OUTPUT_DIR, f"{country_id}.json")
            with open(outfile, "w", encoding="utf-8") as f:
                json.dump(all_results[country_id], f, ensure_ascii=False, indent=2)

            print(f"Saved: {outfile}")
            time.sleep(1)

        # Save all results
        with open(os.path.join(OUTPUT_DIR, "all_results.json"), "w", encoding="utf-8") as f:
            json.dump(all_results, f, ensure_ascii=False, indent=2)

        print(f"\n\nDone! Researched {len(TRACEDATA_COUNTRIES)} countries.")
        browser.close()

if __name__ == "__main__":
    main()
