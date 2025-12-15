import requests
from bs4 import BeautifulSoup
import pandas as pd
from datetime import datetime, timedelta
import time

def scrape_wayback_machine(url, date_str):

    wayback_url = f"https://web.archive.org/web/{date_str}/{url}"
    try:
        response = requests.get(wayback_url, timeout=10)
        if response.status_code == 200:
            return response.text
        else:
            print(f"No archive found for {url} on {date_str}")
            return None
    except Exception as e:
        print(f"Error {e}")
        return None


def scrape_lemonde(date_str):
    url = "https://www.lemonde.fr/sante/"
    html = scrape_wayback_machine(url, date_str)
    
    if not html:
        return []
    
    soup = BeautifulSoup(html, "html.parser")
    headlines_list = []
    
    for tag in ["h1", "h2", "h3"]:
        for heading in soup.find_all(tag):
            text = heading.get_text(strip=True)
            if text and len(text) > 20:  
                headlines_list.append({
                    "headline": text,
                    "source": "Le Monde",
                    "date": date_str
                })
    
    return headlines_list


def scrape_lefigaro(date_str):
    url = "https://www.lefigaro.fr/"
    html = scrape_wayback_machine(url, date_str)
    
    if not html:
        return []
    
    soup = BeautifulSoup(html, "html.parser")
    headlines_list = []
    
    for tag in ["h1", "h2", "h3"]:
        for heading in soup.find_all(tag):
            text = heading.get_text(strip=True)
            if text and len(text) > 20:
                headlines_list.append({
                    "headline": text,
                    "source": "Le Figaro",
                    "date": date_str
                })
    
    return headlines_list

def scrape_france24(date_str):
    url = "https://www.france24.com/fr/"
    html = scrape_wayback_machine(url, date_str)
    
    if not html:
        return []
    
    soup = BeautifulSoup(html, "html.parser")
    headlines_list = []
    
    for tag in ["h1", "h2", "h3"]:
        for heading in soup.find_all(tag):
            text = heading.get_text(strip=True)
            if text and len(text) > 20:
                headlines_list.append({
                    "headline": text,
                    "source": "France 24",
                    "date": date_str
                })
    
    return headlines_list

def scrape_covid_period_2020():

    
    important_dates = [
        "20200315",  # Mid-March = lockdowns begin
        "20200401",  # April = peak of first wave in the eastern 
        "20200515",  # May = initial reopening discussions
        "20200701",  # July = summer
        "20200915",  # September = second wave start
        "20201101",  # November = second wave peak
        "20201215",  # Mid-December = vaccine rollouts begin
    ]
    
    all_headlines = []
    
    for date in important_dates:
        print(f"\nScraping headlines from {date}...")
        
        # Le Monde
        try:
            lemonde_headlines = scrape_lemonde(date)
            all_headlines.extend(lemonde_headlines)
            print(f"  Le Monde {len(lemonde_headlines)} headlines")
            time.sleep(2)  
        except Exception as e:
            print(f"  Le Monde error {e}")
        
        # Le Figaro
        try:
            lefigaro_headlines = scrape_lefigaro(date)
            all_headlines.extend(lefigaro_headlines)
            print(f"  Le Figaro {len(lefigaro_headlines)} headlines")
            time.sleep(2)
        except Exception as e:
            print(f"  Le Figaro error {e}")

         # France 24
        try:
            france24_headlines = scrape_france24(date)
            all_headlines.extend(france24_headlines)
            print(f"  France 24 {len(france24_headlines)} headlines")
            time.sleep(2)
        except Exception as e:
            print(f"  France 24 error {e}")
    
    return all_headlines


def filter_covid_headlines(headlines_list):
    covid_keywords = [
        "covid", "covid-19", "coronavirus", "sars-cov-2",
        "pandémie", "pandémique",
        "quarantaine", "isolement", "confinement", "lockdown",
        "vaccin", "vaccine", "pfizer", "moderna",
        "contagion", "contagions", "infectés",
        "oms", "who", "santé", "santé publique"
    ]
    
    covid_headlines = []
    for item in headlines_list:
        headline_lower = item["headline"].lower()
        if any(keyword in headline_lower for keyword in covid_keywords):
            covid_headlines.append(item)
    
    return covid_headlines


def main():
    print("="*60)
    print("French COVID-19 Archive Scraper")
    print("Using Internet Archive's Wayback Machine")
    print("="*60)
    
    all_headlines = scrape_covid_period_2020()
    
    print(f"\n\nTotal headlines scraped is {len(all_headlines)}")
    
    covid_headlines = filter_covid_headlines(all_headlines)
    print(f"COVID-19 headlines found {len(covid_headlines)}")
    
    if covid_headlines:
        df = pd.DataFrame(covid_headlines)
        
        df["language"] = "French"
        
        # Reorder columns
        df = df[["headline", "source", "language", "date"]]
        
        output_path = "data/french_covid_headlines_2020.csv"
        df.to_csv(output_path, index=False)
        print(f"\n✓ Saved {len(covid_headlines)} COVID-19 headlines to {output_path}")
        
        # Show sample
        print("\nSample headlines")
        for i, row in df.head(10).iterrows():
            print(f"  [{row['date']}] {row['headline'][:80]}...")
    else:
        print("\n No COVID-19 headlines found")

if __name__ == "__main__":
    main()
