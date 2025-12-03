import requests
from bs4 import BeautifulSoup
import pandas as pd
from datetime import datetime

# SCRAPERS FOR U.S. NEWS WEBSITES

def scrape_cnn():
    url = "https://www.cnn.com/health"
    r = requests.get(url)
    soup = BeautifulSoup(r.text, "html.parser")

    headlines = []
    items = soup.find_all("span", class_="container__headline-text")

    for h in items:
        text = h.get_text(strip=True)
        if text:
            headlines.append({"headline": text, "source": "CNN"})
    return headlines

def scrape_nbc():
    url = "https://www.nbcnews.com/health"
    r = requests.get(url)
    soup = BeautifulSoup(r.text, "html.parser")

    headlines = []
    items = soup.find_all("h2")

    for h in items:
        text = h.get_text(strip=True)
        if text:
            headlines.append({"headline": text, "source": "NBC News"})
    return headlines

def scrape_abc():
    url = "https://abcnews.go.com/Health"
    r = requests.get(url)
    soup = BeautifulSoup(r.text, "html.parser")

    headlines = []
    items = soup.find_all("h2")

    for h in items:
        text = h.get_text(strip=True)
        if text:
            headlines.append({"headline": text, "source": "ABC News"})
    return headlines

def scrape_ap_news():
    url = "https://apnews.com/hub/coronavirus-pandemic"
    r = requests.get(url)
    soup = BeautifulSoup(r.text, "html.parser")

    headlines = []
    items = soup.find_all("h3")

    for h in items:
        text = h.get_text(strip=True)
        if text:
            headlines.append({"headline": text, "source": "AP News"})
    return headlines

def scrape_fox():
    url = "https://www.foxnews.com/category/health/infectious-disease"
    r = requests.get(url)
    soup = BeautifulSoup(r.text, "html.parser")

    headlines = []
    items = soup.find_all("h2")

    for h in items:
        text = h.get_text(strip=True)
        if text:
            headlines.append({"headline": text, "source": "Fox News"})
    return headlines

# COVID KEYWORD FILTERING
covid_keywords = [
    "covid", "coronavirus", "covid-19", "pandemic", "virus",
    "omicron", "delta", "variant", "vaccine", "vaccination", "booster",
    "lockdown", "quarantine", "cases", "infection", "hospitalization",
    "death", "mask", "cdc", "public health"
]

def is_covid_related(text):
    text_lower = text.lower()
    return any(k in text_lower for k in covid_keywords)

# COLLECT & FILTER U.S. HEADLINES
def collect_us_headlines():
    data = []
    data.extend(scrape_cnn())
    data.extend(scrape_nbc())
    data.extend(scrape_abc())
    data.extend(scrape_ap_news())
    data.extend(scrape_fox())

    df = pd.DataFrame(data)
    df["language"] = "English"
    df["date_collected"] = datetime.now().date()

    # Save raw headlines first
    df.to_csv("data/us_headlines.csv", index=False)
    print("Saved raw U.S. headlines → data/us_headlines.csv")

    # Apply COVID filtering
    covid_df = df[df["headline"].apply(is_covid_related)]
    covid_df.to_csv("data/us_covid_headlines.csv", index=False)
    print("Saved U.S. COVID headlines → data/us_covid_headlines.csv")
