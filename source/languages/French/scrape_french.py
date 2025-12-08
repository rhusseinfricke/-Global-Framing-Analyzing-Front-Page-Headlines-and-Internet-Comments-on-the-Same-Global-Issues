import requests
from bs4 import BeautifulSoup
import pandas as pd
from datetime import datetime

# SCRAPERS for FRENCH NEWS WEBSITES 
def scrape_lemonde(): 
    #url = "https://www.lemonde.fr/?preferred_lang=fr"
    url = "https://www.lemonde.fr/sante/"
    r = requests.get(url)
    soup = BeautifulSoup(r.text, "html.parser")

    headlines = []
    items = soup.find_all("p", class_="article__title") # TODO double check this is right

    for h in items: 
        text = h.get_text(strip=True)
        if text:
            headlines.append({"headline": text, "source": "Le Monde"})
    
    return headlines
    

def scrape_lefigaro(): 
    url = "https://www.lefigaro.fr/"
    r = requests.get(url)
    soup = BeautifulSoup(r.text, "html.parser")

    headlines = []
    items = soup.find_all("h2") # TODO double check this is right 

    for h in items: 
        text = h.get_text(strip=True)
        if text:
            headlines.append({"headline": text, "source": "Le Figaro"})
    return headlines


        
def scrape_france24(): 
    url = "https://www.france24.com/fr/"
    r = requests.get(url)
    soup = BeautifulSoup(r.text, "html.parser")

    headlines = []
    items = soup.find_all("h2") # TODO double check this is right

    for h in items: 
        text = h.get_text(strip=True)
        if text: 
            headlines.append({"headline": text, "source": "France24"})
    return headlines

# COVID KEYWORD FILTERING 
covid_keywords = [
    "covid", "coronavirus", "covid-19", "pandemic", "virus",
    "omicron", "delta", "vaccine", "vaccination", "booster",
    "lockdown", "cases", "infection", "death toll", "hospital"
]

# TODO fill out covid keywords french 
covid_keywords_french = [
    "covid", "covid-19", "coronavirus", "pandemie", "pandémie", "virus",
    "omicron", "delta", "vaccin", "vaccination", "rappel", "confinement",
    "cas", "infection", "hospitalisation", "hôpital", "décès", "masque",
    "test", "isolement", "quarantaine"
]


def is_covid_related(text): 
    text_lower = text.lower()
    if any(k in text_lower for k in covid_keywords):
        return True
    if any(k in text for k in covid_keywords_french):
        return True
    return False


# FILTER FUNCTION 
def filter_covid_headlines(input_csv="data/french_headlines.csv", 
                           output_csv="data/french_covid_headlines.csv"):
    
    df = pd.read_csv(input_csv)
    covid_df = df[df["headline"].apply(is_covid_related)]
    covid_df.to_csv(output_csv, index=False)

    print(f"Saved French COVID-19 headlines -> {output_csv}")


# COLLECT & FILTER FRENCH HEADLINES 
def collect_all_french_headlines(): 
    data = []
    data.extend(scrape_lemonde())
    data.extend(scrape_lefigaro())
    data.extend(scrape_france24())

    df = pd.DataFrame(data)
    df["language"] = "French"
    df["data_collected"] = datetime.now().date()

    # save raw headlines 
    df.to_csv("data/french_headlines.csv", index=False)
    print("Saved French headlines -> data/french_headlines.csv")

    # COVID headlines 
    covid_df = df[df["headline"].apply(is_covid_related)]
    covid_df.to_csv("data/french_covid_headlines.csv", index=False)
    print("Saved French Covid-19 headlines -> data/french_covid_headlines.csv")

