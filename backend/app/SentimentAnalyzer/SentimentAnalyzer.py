import torch
from transformers import AutoModelForSequenceClassification, AutoTokenizer
import numpy as np
import pandas as pd

class SentimentAnalyzer:
    def __init__(self, model_name='distilbert-base-uncased-finetuned-sst-2-english'):
        self.device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
        
        try:
            self.tokenizer = AutoTokenizer.from_pretrained(model_name)
            self.model = AutoModelForSequenceClassification.from_pretrained(model_name).to(self.device)
        except Exception as e:
            print(f"Model loading error: {e}")
            raise
        
    def analyze_sentiment(self, comments, batch_size=32):
        if not comments:
            return pd.DataFrame()
        
        results = []
        
        for i in range(0, len(comments), batch_size):
            batch = comments[i:i+batch_size]
            
            inputs = self.tokenizer(batch, 
                        padding=True, 
                        truncation=True, 
                        return_tensors='pt')
            inputs = {k: v.to(self.device) for k, v in inputs.items()}

            try:
                with torch.no_grad():
                    outputs = self.model(**inputs)
                    predictions = torch.softmax(outputs.logits, dim=1)
                    sentiment_scores = predictions.cpu().numpy()
            
                batch_results = [
                    {
                        'comment': comment,
                        'negative_score': scores[0],
                        'positive_score': scores[1],
                        'sentiment': 'Positive' if scores[1] > scores[0] else 'Negative'
                    } 
                    for comment, scores in zip(batch, sentiment_scores)
                ]
                
                results.extend(batch_results)
            
            except Exception as e:
                print(f"Sentiment analysis error in batch: {e}")
        
        return pd.DataFrame(results)
    
    
# Example usage
#def main():
#    # Sample comments
#    comments = [
#        "This product is amazing and works perfectly!",
#        "Terrible experience, would not recommend.",
#        "Average product, nothing special.",
#        "Absolutely love the features and design!"
#    ]
#    
#    # Initialize analyzer
#    analyzer = SentimentAnalyzer()
#    
#    # Perform sentiment analysis
#    results = analyzer.advanced_sentiment_analysis(comments)
#    print(results)

# Uncomment to run
#main()

#print("Sentiment Analysis Model Prepared")