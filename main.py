import logging
from data_ingestion import fetch_stock_data
from strategy import generate_signals
from ml_model import train_ml_model
from sheet_logger import open_sheet, update_trade_log, update_summary, update_win_ratio
from telegram_alert import send_telegram_alert
import pandas as pd

logging.basicConfig(level=logging.INFO)

TICKERS = ['RELIANCE.NS', 'INFY.NS', 'HDFCBANK.NS']
CRED_PATH = 'your-google-creds.json'
SHEET_NAME = 'AlgoTradeLog'
BOT_TOKEN = 'your-telegram-bot-token'
CHAT_ID = 'your-chat-id'

def main():
    # Data Ingestion
    logging.info("Fetching data...")
    stock_data = fetch_stock_data(TICKERS)
    all_trades = []
    signals = {}

    # Trading Strategy
    for ticker, df in stock_data.items():
        df = generate_signals(df)
        signals[ticker] = df
        in_trade = False
        for idx, row in df.iterrows():
            if row['Signal'] and not in_trade:
                buy_price = row['Close']
                buy_date = row['Date']
                in_trade = True
                msg = f"{ticker}: BUY @ {buy_price:.2f} on {buy_date}"
                send_telegram_alert(BOT_TOKEN, CHAT_ID, msg)
            elif in_trade and row['RSI'] > 70:
                sell_price = row['Close']
                sell_date = row['Date']
                pnl = sell_price - buy_price
                trade = {
                    'Ticker': ticker,
                    'Buy_Date': buy_date,
                    'Buy_Price': buy_price,
                    'Sell_Date': sell_date,
                    'Sell_Price': sell_price,
                    'PnL': pnl
                }
                all_trades.append(trade)
                in_trade = False
                msg = f"{ticker}: SELL @ {sell_price:.2f} on {sell_date} | PnL: {pnl:.2f}"
                send_telegram_alert(BOT_TOKEN, CHAT_ID, msg)
    trades_df = pd.DataFrame(all_trades)

    # ML Automation (Bonus)
    for ticker, df in signals.items():
        _, acc = train_ml_model(df)
        logging.info(f"{ticker} ML accuracy: {acc:.2%}")

    # Google Sheets Logging
    sh = open_sheet(SHEET_NAME, CRED_PATH)
    update_trade_log(sh, trades_df)
    total_pnl = trades_df['PnL'].sum()
    win_ratio = (trades_df['PnL'] > 0).mean()
    update_summary(sh, pd.DataFrame({'Total_PnL': [total_pnl]}))
    update_win_ratio(sh, win_ratio)

if __name__ == "__main__":
    main()
