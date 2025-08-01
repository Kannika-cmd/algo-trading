from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score
import pandas as pd

def add_macd(df):
    exp12 = df['Close'].ewm(span=12, adjust=False).mean()
    exp26 = df['Close'].ewm(span=26, adjust=False).mean()
    df['MACD'] = exp12 - exp26
    return df

def train_ml_model(df):
    df = add_macd(df)
    df = df.dropna()
    df['Target'] = (df['Close'].shift(-1) > df['Close']).astype(int)
    feature_cols = ['RSI', 'MACD', 'Volume']
    X = df[feature_cols].dropna()
    y = df.loc[X.index, 'Target']
    model = DecisionTreeClassifier()
    model.fit(X, y)
    preds = model.predict(X)
    accuracy = accuracy_score(y, preds)
    return model, accuracy
