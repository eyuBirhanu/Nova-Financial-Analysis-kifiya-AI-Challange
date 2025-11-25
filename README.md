# Financial News Sentiment & Stock Price Prediction

## 1. Project Overview
This project analyzes the correlation between financial news sentiment and stock market movements. It utilizes a modular Python pipeline to process data, calculate technical indicators (SMA, RSI, MACD), and perform Natural Language Processing (NLP) on news headlines.

## 2. Folder Structure
- **data/**: Contains raw CSV files (e.g., `raw_analyst_ratings.csv`, `AAPL.csv`).
- **src/**: Source code modules.
    - `data_loader.py`: Handles data ingestion and date normalization.
    - `financial_analyzer.py`: Computes technical indicators.
    - `sentiment_analyzer.py`: Calculates polarity scores using TextBlob.
- **notebooks/**: Jupyter notebooks for EDA and final reporting.

## 3. Installation
1. Clone the repo.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt