from textblob import TextBlob
import pandas as pd

class SentimentAnalyzer:
    """
    A class to perform sentiment analysis on text data.
    """
    def __init__(self, df, text_column='headline'):
        self.df = df
        self.text_column = text_column

    def get_sentiment(self, text):
        """Returns polarity score: -1 (Negative) to 1 (Positive)."""
        try:
            return TextBlob(str(text)).sentiment.polarity
        except:
            return 0.0

    def analyze_sentiment(self):
        """Applies sentiment analysis to the dataframe."""
        print("Calculating sentiment scores... this may take a moment.")
        self.df['sentiment_score'] = self.df[self.text_column].apply(self.get_sentiment)
        
        # Classify sentiment
        self.df['sentiment_class'] = self.df['sentiment_score'].apply(
            lambda x: 'Positive' if x > 0 else ('Negative' if x < 0 else 'Neutral')
        )
        return self.df

    def aggregate_daily_sentiment(self):
        """Averages sentiment scores by date."""
        # Ensure we just have the date part for grouping
        self.df['date_only'] = self.df['date'].dt.date
        daily_sentiment = self.df.groupby('date_only')['sentiment_score'].mean()
        return daily_sentiment