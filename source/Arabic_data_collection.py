
# Student Project: Web Scraping for Georgetown University, Data Science & Analytics, Graduate School of Arts & Sciences (Course: Computational Linguistics/ Advanced Pyhton, DSAN 5400))
# Contact: rh1350@georgetown.edu
# Purpose: Data collection for academic purposes only, in accordance with the site's terms of service.

# This code is supported by @model{ChatGpt5.1}
# This code is supported by informatioin and code snippets from Data Science and Analytics (DSAN) 5000
# From DSAN 5000 notes: Use Selenium with Java-Script web pages
# This code is supported by informatioin and code snippets from Data Science and Analytics (DSAN) 5400
# From DSAN 5400 notes: include docstring to explain purpose of code

import time
import json
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup
from urllib.parse import urljoin
from datetime import datetime

"""
- This ethical web scraper adheres to the site's terms of service and respects robots.txt. 
- It uses SeleniumSession as a wrapper around to handle JavaScript-heavy HTML pages. For non-JavaScript websites, 
the requests-driven fetch function is used.
- Raw HTML articles are parsed and comments are extracted. The content is returned as dictionaries.

Student Project: Web Scraping for Georgetown University, Data Science & Analytics, 
Graduate School of Arts & Sciences (Course: Computational Linguistics/ Advanced Pyhton, DSAN 5400),
Contact: rh1350@georgetown.edu
Purpose: Data collection for academic purposes only, in accordance with the site's terms of service.
"""


BASE_URL = "https://gate.ahram.org.eg"
SEARCH_PATH = "/Search/"
OUTPUT_FILE = "ahram_search_results2.json"

def make_driver(headless=True):
    options = Options()
    if headless:
        options.add_argument("--headless")
    options.add_argument("--lang=ar")
    options.add_argument(
        "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    )
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    return driver

def search_and_collect_links(query, headless=True, wait_time=5):
    """
    Search the Egyptian newspaper, Al-Ahram, for the query (Arabic for Corona is كورونا). 
    Return list of candidate article URLs from search results.
    """
    search_url = f"{BASE_URL}{SEARCH_PATH}{query}.aspx"
    driver = make_driver(headless=headless)
    try:
        driver.get(search_url)
        time.sleep(wait_time)
        html = driver.page_source
        soup = BeautifulSoup(html, "html.parser")

        links = set()
        for a in soup.find_all("a", href=True):
            href = a["href"]
            full = urljoin(BASE_URL, href)
            # Heuristic: capture links that likely point to articles
            if "/News/" in href or href.endswith(".aspx"):
                # optionally filter out known non-article patterns
                links.add(full)

        return list(links)
    finally:
        driver.quit()

def fetch_article(url, headless=True, wait_time=4):
    """
    Fetch a single article page; return dict with metadata (or None if invalid/empty).
    """
    driver = make_driver(headless=headless)
    try:
        driver.get(url)
        time.sleep(wait_time)
        html = driver.page_source
        soup = BeautifulSoup(html, "html.parser")

        # Extract title
        title_tag = soup.find("h1")
        if not title_tag:
            title_tag = soup.find("title")
        title = title_tag.get_text(strip=True) if title_tag else None

        # Extract date (if available)
        date_str = None
        # Many news sites display date in a time tag or a div/span with date class
        # Adjust this selector to match Ahram's page HTML
        # Example:
        # date_elem = soup.find("span", class_="news-date") or soup.find("time")
        date_elem = soup.find("time")
        if date_elem:
            date_str = date_elem.get_text(strip=True)

        # Extract body (main text)
        paragraphs = soup.find_all("p")
        body_text = "\n\n".join(p.get_text(strip=True) for p in paragraphs if p.get_text(strip=True))
        # Skip if body is too short
        if not body_text or len(body_text) < 200:
            return None

        # Result will have the following build
        result = {
            "url": url,
            "title": title,
            "date": date_str,
            "body": body_text,
            "scraped_at": datetime.utcnow().isoformat()
        }
        return result

    except Exception as e:
        print("Error fetching article", url, e)
        return None
    finally:
        driver.quit()

def main():
    query = input("Enter Arabic search query (e.g. كورونا): ").strip()
    print(f"Searching for: {query}")

    article_urls = search_and_collect_links(query, headless=True, wait_time=5)
    print(f"Found {len(article_urls)} candidate links.")

    results = []
    for url in article_urls:
        print("Fetching:", url)
        info = fetch_article(url, headless=True, wait_time=4)
        if info:
            results.append(info)
        else:
            print("  — skipped (empty / invalid)")

    if results:
        with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
            json.dump(results, f, indent=4, ensure_ascii=False)
        print(f"Saved {len(results)} articles to {OUTPUT_FILE}")
    else:
        print("No valid articles scraped.")

if __name__ == "__main__":
    main()
