from transformers import pipeline

sentiment_model = pipeline(
    "sentiment-analysis",
    model="distilbert-base-uncased-finetuned-sst-2-english"
)

def detect_sentiment(text):
    result = sentiment_model(text)[0]['label']
    
    if result == "POSITIVE":
        return "positive"
    else:
        return "negative"

def chatbot(query):
    
    sentiment = detect_sentiment(query)

    if sentiment == "positive":
        response = "😊 Great! I’m glad you’re interested. Let me explain it simply."
        
    elif sentiment == "negative":
        response = "😔 I understand it feels difficult. Don’t worry, I’ll explain it step by step."
        
    else:
        response = "Here’s a simple explanation."

    return response, sentiment