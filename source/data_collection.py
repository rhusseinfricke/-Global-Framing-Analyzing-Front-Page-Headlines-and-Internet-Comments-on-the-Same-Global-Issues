#from source.languages.Bangla.scrape_bangla import collect_all_bangla_headlines
#from source.languages.English.scrape_english import collect_us_headlines
from languages.French.scrape_french import collect_all_french_headlines

def collect_all_headlines():
    #collect_all_bangla_headlines()
    #collect_us_headlines()
    collect_all_french_headlines()

if __name__ == "__main__":
    collect_all_headlines()