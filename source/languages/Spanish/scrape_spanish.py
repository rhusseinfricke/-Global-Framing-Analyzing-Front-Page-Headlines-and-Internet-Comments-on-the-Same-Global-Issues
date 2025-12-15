import requests
from bs4 import BeautifulSoup
import pandas as pd
from datetime import datetime, timedelta
import time

#Uses wayback machine to scrape headlines from archives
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

#scrape headlines from BBC Mundo 
def get_bbc_mundo_archive(date_str):
    url = "https://www.bbc.com/mundo"
    html = scrape_wayback_machine(url, date_str)
    
    if not html:
        return []
    
    soup = BeautifulSoup(html, "html.parser")
    headlines_list = []
    
    # Extract headlines from multiple levels of headings
    for tag in ["h1", "h2", "h3"]:
        for heading in soup.find_all(tag):
            text = heading.get_text(strip=True)
            if text and len(text) > 20:  
                headlines_list.append({
                    "headline": text,
                    "source": "BBC Mundo",
                    "date": date_str
                })
    
    return headlines_list

#scrapes headlines from el pais
def get_el_pais_archive(date_str):
    url = "https://elpais.com"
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
                    "source": "El País",
                    "date": date_str
                })
    
    return headlines_list


# Scrapes headlines from key dates during COVID-19 pandemic in 2020
def scrape_covid_period_2020():

    # Key dates capturing major phases of COVID-19 pandemic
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
        
        # BBC Mundo
        try:
            bbc_headlines = get_bbc_mundo_archive(date)
            all_headlines.extend(bbc_headlines)
            print(f"  BBC Mundo {len(bbc_headlines)} headlines")
            time.sleep(2)  
        except Exception as e:
            print(f"  BBC Mundo error {e}")
        
        # El País
        try:
            elpais_headlines = get_el_pais_archive(date)
            all_headlines.extend(elpais_headlines)
            print(f"  El País {len(elpais_headlines)} headlines")
            time.sleep(2)
        except Exception as e:
            print(f"  El País error {e}")
    
    return all_headlines


# Filter headlines for COVID-19 related content by matching given keywords
def filter_covid_headlines(headlines_list):
    covid_keywords = [
        "covid", "covid-19", "coronavirus", "sars-cov-2",
        "pandemia", "pandemic",
        "cuarentena", "quarantine", "confinamiento", "lockdown",
        "vacuna", "vaccine", "pfizer", "moderna",
        "contagio", "contagios", "infectados",
        "oms", "who", "sanidad", "salud pública"
    ]
    
    covid_headlines = []
    for item in headlines_list:
        headline_lower = item["headline"].lower()
        if any(keyword in headline_lower for keyword in covid_keywords):
            covid_headlines.append(item)
    
    return covid_headlines


def main():
    print("="*60)
    print("Spanish COVID-19 Archive Scraper")
    print("Using Internet Archive's Wayback Machine")
    print("="*60)
    
    # Scrape all headlines from specified dates
    all_headlines = scrape_covid_period_2020()
    
    print(f"\n\nTotal headlines scraped is {len(all_headlines)}")
    
    # Filter for COVID-19 specific content
    covid_headlines = filter_covid_headlines(all_headlines)
    print(f"COVID-19 headlines found {len(covid_headlines)}")
    
    # Save to CSV if there are results
    if covid_headlines:
        df = pd.DataFrame(covid_headlines)
        
        df["language"] = "Spanish"
        
        # Reorder columns for consistency
        df = df[["headline", "source", "language", "date"]]
        
        output_path = "data/spanish_covid_headlines_2020.csv"
        df.to_csv(output_path, index=False)
        print(f"\n✓ Saved {len(covid_headlines)} COVID-19 headlines to {output_path}")
        
        # Display sample results
        print("\nSample headlines")
        for i, row in df.head(10).iterrows():
            print(f"  [{row['date']}] {row['headline'][:80]}...")
    else:
        print("\n No COVID-19 headlines found")

if __name__ == "__main__":
    main()
