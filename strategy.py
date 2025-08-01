import pandas as pd

def compute_RSI(df, n=14):
    delta = df['Close'].diff()
    gain = (delta.where(delta > 0, 0)).rolling(window=n).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=n).mean()
    rs = gain / loss.replace(0, 1)  # avoid div by zero
    df['RSI'] = 100 - (100 / (1 + rs))
    return df

def compute_SMA(df, periods=[20, 50]):
    for p in periods:
        df[f'SMA_{p}'] = df['Close'].rolling(window=p).mean()
    return df

def generate_signals(df):
    df = compute_RSI(df)
    df = compute_SMA(df)
    # Buy: RSI < 30 AND 20-SMA crosses above 50-SMA
    df['Signal'] = (
        (df['RSI'] < 30)
        & (df['SMA_20'] > df['SMA_50'])
        & (df['SMA_20'].shift(1) <= df['SMA_50'].shift(1))
    ).astype(int)
    return df
