import re 
import json
import pandas as pd
from source.preprocessing import ( # couldn't find source 
    remove_punctuation,
    normalize_whitespace,
    drop_short_headlines,
    lowercase
)

# French stopwords 

# TODO fill in french stopwords
french_stopwords = set([

])

def remove_french_stopwords(text):
    tokens = text.split()
    filtered = [word for word in tokens if word not in french_stopwords]
    return " ".join(filtered)

def preprocess_french_text(text): 
    text = lowercase(text)
    text = remove_punctuation(text)
    text = normalize_whitespace(text)
    text = remove_french_stopwords(text)
    return text

def preprocess_french_df(df): 
    df = df.copy()
    df["cleaned"] = df["headline"].apply(preprocess_french_text)
    df = drop_short_headlines(df)
    return df


