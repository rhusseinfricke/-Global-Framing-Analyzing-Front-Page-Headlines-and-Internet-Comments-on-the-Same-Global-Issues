
# Student Project: Web Scraping for Georgetown University, Data Science & Analytics, Graduate School of Arts & Sciences (Course: Computational Linguistics/ Advanced Pyhton, DSAN 5400))
# Contact: rh1350@georgetown.edu
# Purpose: Data collection for academic purposes only, in accordance with the site's terms of service.

# This code is supported by @model{ChatGpt5.1}
# This code is supported by informatioin and code snippets from Data Science and Analytics (DSAN) 5000
# From DSAN 5000 notes: Use Selenium with Java-Script web pages
# This code is supported by informatioin and code snippets from Data Science and Analytics (DSAN) 5400
# From DSAN 5400 notes: include docstring to explain purpose of code


import sys
import os
from pprint import pprint

"""This script imports from text_util.py. It cleans raw Selenium JSON output Arabic text files by extracting titles 
and applying Arabic-specific cleaning, including stop word removal and normalization. Clean text is written to file 
in output path.
"""

# Ensure the script imports the correct text_util
sys.path.insert(0, os.path.dirname(__file__))
import text_util as tu

# Adjust these paths if you want different locations
IN_PATH = "/Users/reemhussein-fricke/Desktop/DSAN_5400/Final_Project_5400/Arabic/ArabicSentiment/data/raw_data/ahram_with_comments.json"
OUT_PATH = "/Users/reemhussein-fricke/Desktop/DSAN_5400/Final_Project_5400/Arabic/ArabicSentiment/data/clean_preprocessed/cleaned_aahram_with_comments.json.jsonl"
JSON_PATH = "title"  # change to meta.title or other nested path if needed
LANG = "arabic"

# Ensure the output directory exists
os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)

def main():
    print(f"IN_PATH: {IN_PATH}")
    print(f"OUT_PATH: {OUT_PATH}")
    print(f"JSON_PATH: {JSON_PATH}")
    print(f"LANG: {LANG}")

    # 1) Run in-memory to inspect results (no file written)
    cleaned_list = tu.clean_file(
        in_path=IN_PATH,
        out_path=None,  # We don't need to write the file in this step
        json_path=JSON_PATH,
        lang=LANG,
        remove_stopwords=True,
        min_token_len=2
    )
    print("clean_file(in-memory) returned count:", len(cleaned_list))
    if cleaned_list:
        print("First 5 cleaned records (showing headline -> cleaned):")
        for rec in cleaned_list[:5]:
            if isinstance(rec, dict):
                print("HEADLINE:", rec.get("headline"))
                print("CLEANED :", rec.get("cleaned"))
                print("---")
            else:
                pprint(rec)

    # 2) Write output file (JSONL)
    tu.clean_file(
        in_path=IN_PATH,
        out_path=OUT_PATH,
        json_path=JSON_PATH,
        lang=LANG,
        remove_stopwords=True,
        min_token_len=2,
        return_tokens=False,
    )
    print("Wrote cleaned file to:", OUT_PATH)


if __name__ == "__main__":
    main()
