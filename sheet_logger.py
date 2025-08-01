import pygsheets
import pandas as pd

def open_sheet(sheet_name, credentials_path):
    gc = pygsheets.authorize(service_file=credentials_path)
    sh = gc.open(sheet_name)
    return sh

def update_trade_log(sh, trades_df):
    wks = sh.worksheet_by_title('TradeLog')
    wks.clear()
    wks.set_dataframe(trades_df, (1,1))

def update_summary(sh, summary_df):
    wks = sh.worksheet_by_title('Summary')
    wks.clear()
    wks.set_dataframe(summary_df, (1,1))

def update_win_ratio(sh, win_ratio):
    wks = sh.worksheet_by_title('WinRatio')
    wks.clear()
    wks.update_value('A1', 'Win Ratio')
    wks.update_value('A2', win_ratio)
