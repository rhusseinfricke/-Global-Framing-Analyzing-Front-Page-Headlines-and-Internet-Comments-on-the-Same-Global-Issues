import re
import pandas as pd
import nltk

# Download if needed
try:
    nltk.data.find("corpora/stopwords")
except:
    nltk.download("stopwords")

from nltk.corpus import stopwords
from source.preprocessing import (
    remove_punctuation,
    lowercase,
    normalize_whitespace,
    drop_short_headlines
)

english_stopwords = set(stopwords.words("english"))

def remove_english_stopwords(text):
    tokens = text.split()
    filtered = [word for word in tokens if word not in english_stopwords]
    return " ".join(filtered)

def preprocess_english_text(text):
    text = lowercase(text)
    text = remove_punctuation(text)
    text = normalize_whitespace(text)
    text = remove_english_stopwords(text)
    return text

def preprocess_english_df(df):
    df = df.copy()
    df["cleaned"] = df["headline"].apply(preprocess_english_text)
    df = drop_short_headlines(df)
    return df
