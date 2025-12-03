import requests
from bs4 import BeautifulSoup
import pandas as pd
from datetime import datetime

# SCRAPERS FOR BANGLA NEWS WEBSITES 
def scrape_bbc_bangla():
    url = "https://www.bbc.com/bengali"
    r = requests.get(url)
    soup = BeautifulSoup(r.text, "html.parser")

    headlines = []
    for h in soup.find_all("h3"):
        text = h.get_text(strip=True)
        if text:
            headlines.append({"headline": text, "source": "BBC Bangla"})
    return headlines


def scrape_prothom_alo():
    url = "https://www.prothomalo.com"
    r = requests.get(url)
    soup = BeautifulSoup(r.text, "html.parser")

    headlines = []
    items = soup.find_all("h3", {"class": "headline-title"})

    for h in items:
        text = h.get_text(strip=True)
        if text:
            headlines.append({"headline": text, "source": "Prothom Alo"})
    return headlines


def scrape_bdnews24():
    url = "https://bdnews24.com"
    r = requests.get(url)
    soup = BeautifulSoup(r.text, "html.parser")

    headlines = []
    items = soup.find_all("h1")

    for h in items:
        text = h.get_text(strip=True)
        if text:
            headlines.append({"headline": text, "source": "BDNews24"})
    return headlines

# COVID KEYWORD FILTERING
covid_keywords = [
    "covid", "coronavirus", "covid-19", "pandemic", "virus",
    "omicron", "delta", "vaccine", "vaccination", "booster",
    "lockdown", "cases", "infection", "death toll", "hospital"
]

covid_keywords_bangla = [
    "করোনা", "কোভিড", "কোভিড-১৯", "মহামারি", "ভাইরাস",
    "ওমিক্রন", "ডেল্টা", "টিকা", "টিকাদান",
    "লকডাউন", "সংক্রমণ", "মৃত্যু", "হাসপাতাল"
]

def is_covid_related(text):
    text_lower = text.lower()
    if any(k in text_lower for k in covid_keywords):
        return True
    if any(k in text for k in covid_keywords_bangla):
        return True
    return False

# FILTER FUNCTION

def filter_covid_headlines(input_csv="data/bangla_headlines.csv",
                           output_csv="data/bangla_covid_headlines.csv"):

    df = pd.read_csv(input_csv)
    covid_df = df[df["headline"].apply(is_covid_related)]
    covid_df.to_csv(output_csv, index=False)

    print(f"Saved Bangla COVID-19 headlines → {output_csv}")


# COLLECT & FILTER BANGLA HEADLINES
def collect_all_bangla_headlines():
    data = []
    data.extend(scrape_bbc_bangla())
    data.extend(scrape_prothom_alo())
    data.extend(scrape_bdnews24())

    df = pd.DataFrame(data)
    df["language"] = "Bangla"
    df["date_collected"] = datetime.now().date()

    # Save raw headlines
    df.to_csv("data/bangla_headlines.csv", index=False)
    print("Saved Bangla headlines → data/bangla_headlines.csv")

    # COVID headlines 
    covid_df = df[df["headline"].apply(is_covid_related)]
    covid_df.to_csv("data/bangla_covid_headlines.csv", index=False)
    print("Saved Bangla COVID-19 headlines → data/bangla_covid_headlines.csv")
