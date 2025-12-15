import pandas as pd

sentiment_dictionary = {
    # negative sentiment
    "deces": -1.0, "morts": -1.0, "decede": -1.0,
    "contagion": -0.8, "infections": -0.8, "infecte": -0.7,
    "hopital": -0.6, "hospitalise": -0.7,
    "quarantaine": -0.6, "confinement": -0.7,
    "restrictions": -0.5, "crise": -0.8,
    "urgence": -0.7, "risque": -0.6,
    "danger": -0.7, "grave": -0.6, "critique": -0.8,
    # neutral/negative sentiment
    "cas": -0.2, "patients": -0.1, "preuves": 0.0, "mesures": -0.1,
    # positive sentiment
    "vaccin": 0.6, "vaccination": 0.7, "vaccine": 0.8,
    "gueri": 0.9, "amelioration": 0.7,
    "controle": 0.3, "prevention": 0.4, "protection": 0.5,
    "sante": 0.2, "immunite": 0.5, "traitement": 0.3

    
}

def calculate_sentiment(text):
    total_score = 0.0
    for term, value in sentiment_dictionary.items():
        if term in text:
            total_score += value
    return total_score

def label_sentiment(score):
    THRESHOLD = 0.05
    if score > THRESHOLD:
        return "Positive"
    elif score < -THRESHOLD:
        return "Negative"
    return "Neutral"

def sentiment_analysis(df):
    result_df = df.copy()
    result_df["sentiment_score"] = result_df["cleaned"].apply(calculate_sentiment)
    result_df["sentiment_label"] = result_df["sentiment_score"].apply(label_sentiment)
    return result_df
