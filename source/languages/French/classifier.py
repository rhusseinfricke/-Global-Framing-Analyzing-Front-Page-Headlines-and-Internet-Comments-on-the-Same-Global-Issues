import pandas as pd

sentiment_dictionary = {

    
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
        return "Positivo"
    elif score < -THRESHOLD:
        return "Negativo"
    return "Neutral"

def sentiment_analysis(df):
    result_df = df.copy()
    result_df["sentiment_score"] = result_df["cleaned"].apply(calculate_sentiment)
    result_df["sentiment_label"] = result_df["sentiment_score"].apply(label_sentiment)
    return result_df
