import re
import json
import pandas as pd
from source.preprocessing import (
    remove_punctuation,
    normalize_whitespace,
    drop_short_headlines
)

# Bangla Stopwords

bangla_stopwords = set([
    "এবং", "কিন্তু", "যদি", "না", "হয়", "হয়ে", "হতে", "হয়েছে",
    "তবে", "তাও", "এই", "ওই", "সেই", "এটা", "ওটা", "সেটা",
    "তাদের", "তার", "তোমার", "আমার", "আমরা", "আপনার",
    "একটি", "একটা", "কিছু", "কেউ", "সব", "কখন", "কোথায়",
    "কি", "কেন", "কিভাবে"
])

def remove_bangla_stopwords(text):
    tokens = text.split()
    filtered = [word for word in tokens if word not in bangla_stopwords]
    return " ".join(filtered)

def normalize_bangla_unicode(text):
    # Normalize unicode variations like "য়া" vs "য়া"
    try:
        import unicodedata
        return unicodedata.normalize("NFC", text)
    except:
        return text

def preprocess_bangla_text(text):
    text = normalize_bangla_unicode(text)
    text = remove_punctuation(text)
    text = normalize_whitespace(text)
    text = remove_bangla_stopwords(text)
    return text

def preprocess_bangla_df(df):
    df = df.copy()
    df["cleaned"] = df["headline"].apply(preprocess_bangla_text)
    df = drop_short_headlines(df)
    return df
