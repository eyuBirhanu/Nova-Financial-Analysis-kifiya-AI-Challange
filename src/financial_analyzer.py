import pandas_ta as ta
import matplotlib.pyplot as plt

class FinancialAnalyzer:
    """
    A class to perform technical analysis on stock data.
    """
    def __init__(self, df):
        self.df = df

    def add_moving_average(self, period=20):
        """Adds SMA to the dataframe."""
        column_name = f'SMA_{period}'
        self.df[column_name] = ta.sma(self.df['Close'], length=period)
        return self.df

    def add_rsi(self, period=14):
        """Adds RSI to the dataframe."""
        self.df['RSI'] = ta.rsi(self.df['Close'], length=period)
        return self.df
    
    def add_macd(self):
        """Adds MACD to the dataframe (New Indicator requested by feedback)."""
        macd = ta.macd(self.df['Close'])
        self.df = self.df.join(macd)
        return self.df

    def calculate_daily_returns(self):
        """Calculates daily percentage change."""
        self.df['Daily_Return'] = self.df['Close'].pct_change()
        return self.df