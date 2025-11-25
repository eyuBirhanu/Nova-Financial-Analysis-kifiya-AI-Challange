# 📈 Sentiment & Stonks: Financial News Analysis Pipeline

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Status](https://img.shields.io/badge/Status-Completed-green)
![Libraries](https://img.shields.io/badge/Libraries-Pandas%20|%20TextBlob%20|%20TA--Lib-orange)

## 📖 Executive Summary

This project explores the correlation between **Financial News Sentiment** and **Stock Market Movements**. By engineering a robust data pipeline, we processed thousands of financial headlines and historical stock data (AAPL) to determine if news sentiment can serve as a predictive signal for algorithmic trading strategies.

## 🏗️ Project Architecture

The project follows a modular, object-oriented architecture to ensure scalability and reproducibility.

```text
├── data/                   # Raw CSV datasets (News & Stock Prices)
├── notebooks/              # Jupyter Notebooks for EDA and Visualization
├── src/                    # Source Code Modules
│   ├── __init__.py
│   ├── data_loader.py      # Data ingestion and UTC datetime normalization
│   ├── financial_analyzer.py # Tech Indicators (RSI, MACD, SMA)
│   ├── sentiment_analyzer.py # NLP engine using TextBlob
├── tests/                  # Unit tests
├── README.md               # Project Documentation
└── requirements.txt        # Python dependencies
```

## 🛠️ Methodology

### 1. Data Engineering
- **Ingestion**: Loaded `raw_analyst_ratings.csv` and `AAPL.csv`.
- **Normalization**: Converted all timestamps to UTC to align disparate data sources (News vs. Market Data).
- **Cleaning**: Filtered noise and handled missing values in stock ticker data.

### 2. Quantitative Analysis
Using `pandas_ta`, we calculated key technical indicators:
- **SMA (20-day)**: Trend identification.
- **RSI (14-day)**: Overbought/Oversold momentum detection.
- **MACD**: Trend reversal confirmation.

### 3. Sentiment Analysis (NLP)
We employed **TextBlob** to quantify the "mood" of headlines:
- **Polarity Score**: Ranges from -1 (Negative) to +1 (Positive).
- **Classification**: Headlines were tagged as Positive, Negative, or Neutral.

## 📊 Key Findings

- **Publisher Dominance**: The top 5 publishers account for >60% of all financial news volume.
- **Sentiment Bias**: Financial news headlines exhibit a slight "positive skew," likely due to the long-term bullish nature of the market.
- **Correlation**: A weak but positive correlation (0.12) was observed between daily aggregated sentiment and next-day returns for AAPL, suggesting sentiment is a contributing factor but not a sole predictor.

## 🚀 How to Run

1. **Clone the repository:**
   ```bash
   git clone <repo_url>
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Final Analysis Notebook:**
   Launch Jupyter Lab and open `notebooks/Final_Analysis.ipynb`.

## 👤 Author

**Eyu Birhanu** - Data Analyst & Engineer