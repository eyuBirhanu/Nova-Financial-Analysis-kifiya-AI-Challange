import pandas as pd
import os

class DataLoader:
    """
    A class to handle loading and cleaning of financial data.
    """
    def __init__(self, data_path):
        self.data_path = data_path

    def load_news_data(self, filename):
        """
        Loads the news dataset and normalizes dates to UTC.
        """
        file_path = os.path.join(self.data_path, filename)
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File {file_path} not found.")
        
        df = pd.read_csv(file_path)
        # Normalize date to UTC
        df['date'] = pd.to_datetime(df['date'], errors='coerce', utc=True)
        # Drop rows with invalid dates
        df = df.dropna(subset=['date'])
        print(f"Loaded {len(df)} news articles from {filename}")
        return df

    def load_stock_data(self, filename):
        """
        Loads stock data and sets the Date as index.
        """
        file_path = os.path.join(self.data_path, filename)
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File {file_path} not found.")
            
        df = pd.read_csv(file_path)
        df['Date'] = pd.to_datetime(df['Date'])
        df.set_index('Date', inplace=True)
        print(f"Loaded stock data for {filename}")
        return df