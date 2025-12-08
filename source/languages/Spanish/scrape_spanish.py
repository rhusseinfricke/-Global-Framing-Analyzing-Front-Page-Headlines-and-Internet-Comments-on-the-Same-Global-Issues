import requests
from bs4 import BeautifulSoup
import pandas as pd
from datetime import datetime

# Spanish news source scrapers
def get_bbc_mundo_headlines():
    url = "https://www.bbc.com/mundo"
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    headlines_list = []
    for heading in soup.find_all("h3"):
        text = heading.get_text(strip=True)
        if text:
            headlines_list.append({"headline": text, "source": "BBC Mundo"})
    return headlines_list


def get_el_pais_headlines():
    url = "https://elpais.com"
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    headlines_list = []
    headings = soup.find_all("h2", {"class": "c_t"})
    for heading in headings:
        text = heading.get_text(strip=True)
        if text:
            headlines_list.append({"headline": text, "source": "El País"})
    return headlines_list


def get_el_mundo_headlines():
    url = "https://www.elmundo.es"
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    headlines_list = []
    headings = soup.find_all("h2")
    for heading in headings:
        text = heading.get_text(strip=True)
        if text:
            headlines_list.append({"headline": text, "source": "El Mundo"})
    return headlines_list


def get_la_nacion_headlines():
    url = "https://www.lanacion.com.ar"
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    headlines_list = []
    headings = soup.find_all("h2")
    for heading in headings:
        text = heading.get_text(strip=True)
        if text:
            headlines_list.append({"headline": text, "source": "La Nación"})
    return headlines_list


# COVID-19 related keywords
COVID_TERMS_ENGLISH = [
    "covid", "coronavirus", "covid-19", "pandemic", "virus",
    "omicron", "delta", "vaccine", "vaccination", "booster",
    "lockdown", "cases", "infection", "death toll", "hospital"
]

COVID_TERMS_SPANISH = [
    "covid", "coronavirus", "covid-19", "pandemia", "virus",
    "ómicron", "omicron", "delta", "vacuna", "vacunación",
    "confinamiento", "cuarentena", "casos", "contagio", "infección",
    "muertes", "fallecidos", "hospital", "sanitario", "sanitaria"
]

def check_covid_mention(headline_text):
    lowercase_text = headline_text.lower()
    
    # Check English terms
    for term in COVID_TERMS_ENGLISH:
        if term in lowercase_text:
            return True
    
    # Check Spanish terms
    for term in COVID_TERMS_SPANISH:
        if term in lowercase_text:
            return True
    
    return False


def extract_covid_headlines(source_file="data/spanish_headlines.csv",
                            target_file="data/spanish_covid_headlines.csv"):
    headlines_df = pd.read_csv(source_file)
    only_covid = headlines_df[headlines_df["headline"].apply(check_covid_mention)]
    only_covid.to_csv(target_file, index=False)
    print(f"Saved the Spanish COVID-19 headlines {target_file}")


def scrape_spanish_news():
    all_headlines = []
    
    try:
        all_headlines.extend(get_bbc_mundo_headlines())
    except Exception as err:
        print(f"Error scraping BBC Mundo: {err}")
    
    try:
        all_headlines.extend(get_el_pais_headlines())
    except Exception as err:
        print(f"Error scraping El País: {err}")
    
    try:
        all_headlines.extend(get_el_mundo_headlines())
    except Exception as err:
        print(f"Error scraping El Mundo: {err}")
    
    try:
        all_headlines.extend(get_la_nacion_headlines())
    except Exception as err:
        print(f"Error scraping La Nación: {err}")

    headlines_df = pd.DataFrame(all_headlines)
    headlines_df["language"] = "Spanish"
    headlines_df["date_collected"] = datetime.now().date()

    # Save the headlines
    headlines_df.to_csv("data/spanish_headlines.csv", index=False)
    print("Saved the Spanish headlines to data/spanish_headlines.csv")

    # Filter and save COVID headlines
    only_covid = headlines_df[headlines_df["headline"].apply(check_covid_mention)]
    only_covid.to_csv("data/spanish_covid_headlines.csv", index=False)
    print("Saved the Spanish COVID-19 headlines to data/spanish_covid_headlines.csv")
