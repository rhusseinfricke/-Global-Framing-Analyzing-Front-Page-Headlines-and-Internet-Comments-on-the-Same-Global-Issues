import re
import pandas as pd

def remove_punctuation(text):
    return re.sub(r"[^\w\s]", "", text)

def remove_numbers(text):
    return re.sub(r"\d+", "", text)

def normalize_whitespace(text):
    return re.sub(r"\s+", " ", text).strip()

def lowercase(text):
    return text.lower()

def drop_short_headlines(df, min_words=3):
    return df[df["headline"].apply(lambda x: len(x.split()) >= min_words)]
