import pandas as pd

sentiment_dictionary = {
    # Negative sentiment words
    "muerte": -1.0, "muertos": -1.0, "fallecidos": -1.0,
    "contagio": -0.8, "contagios": -0.8, "infectados": -0.7,
    "hospital": -0.6, "hospitalizados": -0.7,
    "cuarentena": -0.6, "confinamiento": -0.7,
    "restricciones": -0.5, "crisis": -0.8,
    "emergencia": -0.7, "riesgo": -0.6,
    "peligro": -0.7, "grave": -0.6, "critico": -0.8,
    # Moderately negative words
    "casos": -0.2, "pacientes": -0.1, "pruebas": 0.0, "medidas": -0.1,
    # Positive sentiment words
    "vacuna": 0.6, "vacunacion": 0.7, "vacunados": 0.8,
    "recuperados": 0.9, "mejoria": 0.7, "mejora": 0.7,
    "control": 0.3, "prevencion": 0.4, "proteccion": 0.5,
    "salud": 0.2, "inmunidad": 0.5, "tratamiento": 0.3
}

def calculate_sentiment(text):
    
    #Calculate aggregate sentiment score
    
    total_score = 0.0
    for term, value in sentiment_dictionary.items():
        if term in text:
            total_score += value
    return total_score

def label_sentiment(score):
    
    #Classify sentiment score into categories 
    
    THRESHOLD = 0.05
    if score > THRESHOLD:
        return "Positivo"
    elif score < -THRESHOLD:
        return "Negativo"
    return "Neutral"

def sentiment_analysis(df):
    
    #Apply sentiment analysis to DataFrame with 'cleaned' column
    result_df = df.copy()
    result_df["sentiment_score"] = result_df["cleaned"].apply(calculate_sentiment)
    result_df["sentiment_label"] = result_df["sentiment_score"].apply(label_sentiment)
    return result_df
