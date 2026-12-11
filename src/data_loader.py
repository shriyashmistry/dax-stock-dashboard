import pandas as pd
import yfinance as yf
from pathlib import Path

DATA_DIR = Path(__file__).parent.parent / "data"

def _cache_path(tickers, start, end):
    """Creates cache path for downloaded data
    :param tickers: List of tickers to download
    :param start: start date in timestamps
    :param end: end date in timestamps
    :return: cache path to the CSV file in data folder
    """
    tickers_sorted = sorted(tickers)
    path = "_".join(tickers_sorted)
    path = f"{path}_{start.strftime('%Y-%m-%d')}_{end.strftime('%Y-%m-%d')}.csv"
    file = DATA_DIR / path
    return file


def get_prices(tickers, start, end):
    """Downloads data from Yahoo Finance and returns it in a pandas dataframe with adjusted closing prices
       for the given time period.

    :param tickers: List of tickers to download
    :param start: start date in YYYY-MM-DD format
    :param end: end date in YYYY-MM-DD format exclusive
    :return dataframe of tickers data with dates as index and tickers as columns
    :raises ValueError: if there is no data for tickers found while downloading
    """
    start = pd.to_datetime(start)
    end = pd.to_datetime(end)

    file = _cache_path(tickers, start, end)
    if not file.is_file():
        print(f"Downloading data from Yahoo Finance to {file}")
        downloaded_data = yf.download(tickers=tickers, start=start, end=end, auto_adjust=True)
        data_closed = downloaded_data['Close']
        is_empty = data_closed.isna().all()
        any_failed = is_empty.any()
        if any_failed:
            failed_tickers = data_closed.columns[is_empty]
            print(f"{', '.join(failed_tickers)} columns are empty and thus removed")
            data_closed = data_closed.drop(columns=failed_tickers)
            if data_closed.empty:
                raise ValueError(f"No data for any tickers {', '.join(failed_tickers)}, all are removed")
        data_closed = data_closed.ffill()  # To fill the small gaps.
        if not any_failed:
            DATA_DIR.mkdir(exist_ok=True)
            data_closed.to_csv(file)
    else:
        print(f"File {file} already exists in cache. Loading...")
        data_closed = pd.read_csv(file, index_col=0, parse_dates=True)
    return data_closed
