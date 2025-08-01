import yfinance as yf
import pandas as pd

def fetch_stock_data(tickers, period="6mo", interval="1d"):
    data = {}
    for ticker in tickers:
        df = yf.download(ticker, period=period, interval=interval)
        if not df.empty:
            df.reset_index(inplace=True)
            data[ticker] = df
    return data
