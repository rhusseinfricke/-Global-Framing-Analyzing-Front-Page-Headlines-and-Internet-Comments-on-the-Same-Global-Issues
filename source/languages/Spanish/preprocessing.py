import pandas as pd
from source.preprocessing import (
    remove_punctuation,
    lowercase,
    normalize_whitespace,
    drop_short_headlines
)

# Spanish stopwords
SPANISH_STOP_WORDS = {
    "el", "la", "los", "las", "un", "una", "unos", "unas",
    "de", "del", "al", "y", "o", "pero", "porque", "para",
    "por", "en", "con", "sin", "sobre", "tras", "durante",
    "es", "son", "está", "están", "ser", "estar", "ha", "han",
    "hay", "fue", "fueron", "será", "más", "muy", "también",
    "sólo", "solo", "ya", "aún", "así", "como", "cuando",
    "donde", "que", "qué", "cual", "cuál", "quien", "quién",
    "todo", "toda", "todos", "todas", "otro", "otra", "este",
    "esta", "ese", "esa", "aquel", "aquella", "su", "sus",
    "me", "te", "se", "le", "lo", "nos", "les"
}

def filter_stopwords(text):
    #Remove Spanish stopwords to focus on content-bearing words
    tokens = text.split()
    cleaned_tokens = [token for token in tokens if token.lower() not in SPANISH_STOP_WORDS]
    return " ".join(cleaned_tokens)

def remove_accents(text):
    #Normalize Spanish accented characters to plain ASCII
    ACCENT_REPLACEMENTS = {
        "á": "a", "é": "e", "í": "i", 
        "ó": "o", "ú": "u", "ü": "u"
    }
    for accented, plain in ACCENT_REPLACEMENTS.items():
        text = text.replace(accented, plain)
    return text

def clean_spanish_text(text):
 #normalize text
    text = lowercase(text)
    text = remove_accents(text)
    text = remove_punctuation(text)
    text = normalize_whitespace(text)
    text = filter_stopwords(text)
    return text

def process_spanish_dataframe(df):
   #use preprocessing on dataframe
    df_processed = df.copy()
    df_processed["cleaned"] = df_processed["headline"].apply(clean_spanish_text)
    df_processed = drop_short_headlines(df_processed)
    return df_processed
