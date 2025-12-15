import pandas as pd
from source.preprocessing import (
    remove_punctuation,
    lowercase,
    normalize_whitespace,
    drop_short_headlines
)

# French stopwords 

# TODO fill in french stopwords
french_stopwords = {
    "être", "avoir", "a", "au", "aux", "avec", "ce",
    "ces", "dans", "de", "des", "du", "elle", "en",
    "et", "eux", "il", "je", "la", "le", "leur",
    "lui", "ma", "mais", "me", "même", "mes", "moi",
    "mon", "ne", "nos", "notre", "nous", "on", "ou",
    "où", "par", "pas", "pour", "qu", "que", "qui",
    "sa", "se", "ses", "son", "sur", "ta", "te", "tes",
    "toi", "ton", "tu", "un", "une", "vos", "votre",
    "vous", "c", "d", "j", "l", "à", "m", "n", "s", 
    "t", "y", "les", "est"
}


def remove_french_stopwords(text):
    tokens = text.split()
    filtered = [word for word in tokens if word not in french_stopwords]
    return " ".join(filtered)

def remove_accents(text):
    ACCENT_REPLACEMENTS = {
        "á": "a", "à": "a", "é": "e", "è": "e", 
        "í": "i", "ó": "o", "ú": "u", "ü": "u",
        "â": "a", "ê": "e", "î": "i", "ô": "o", "û": "u",
        "œ": "oe", "ç": "c", "ä": "a", "ë": "e", "ï": "i", "ö": "o", "ü": "u"
    }
    for accented, plain in ACCENT_REPLACEMENTS.items():
        text = text.replace(accented, plain)
    return text

def preprocess_french_text(text): 
    text = lowercase(text)
    text = remove_punctuation(text)
    text = normalize_whitespace(text)
    text = remove_french_stopwords(text)
    text = remove_accents(text)
    return text

def process_french_dataframe(df):
    df_processed = df.copy()
    df_processed["cleaned"] = df_processed["headline"].apply(preprocess_french_text)
    df_processed = drop_short_headlines(df_processed)
    return df_processed

