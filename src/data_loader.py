import pandas as pd
import yfinance as yf


def get_prices(tickers, start, end):
    """Downloads data from Yahoo Finance and returns it in a pandas dataframe
       for the give time period.

    :param tickers: List of tickers to download
    :param start: start date in YYYY-MM-DD format
    :param end: end date in YYYY-MM-DD format exclusive
    :return: dataframe of tickers data with dates as index and tickers as columns
    """
    start = pd.to_datetime(start)
    end = pd.to_datetime(end)

    return yf.download(tickers=tickers, start=start, end=end, auto_adjust=True)['Close']
