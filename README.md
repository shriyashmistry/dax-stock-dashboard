# dax-stock-dashboard

A Python tool that downloads DAX stock prices, analyzes returns and risk, and visualizes the results.

>  **Work in progress.** Version 1.0 (terminal program with charts) is in development.
> 
> **Purpose** is to learn and develop skills around data engineering and financial analysis in Python

## Planned features (v1.0)

- Download daily prices for DAX stocks via [yfinance](https://github.com/ranaroussi/yfinance), with local CSV caching
- Daily returns, moving averages (MA20 / MA50), total return and annualized volatility
- Summary table per stock
- Charts: price with moving averages, return histogram, normalized performance comparison

Example tickers: `SAP.DE`, `SIE.DE`, `ALV.DE`, `MRK.DE`, `DTE.DE`

## Project structure

```
dax-stock-dashboard/
├── data/               # cached price data (not tracked by git)
├── notebooks/          # exploration
├── src/
│   ├── data_loader.py  # download + cache
│   ├── analysis.py     # returns, averages, statistics
│   └── plots.py        # charts
├── tests/
└── main.py             # entry point
```

## Getting started

Tested with Python 3.14.5
```bash
git clone https://github.com/shriyashmistry/dax-stock-dashboard.git
cd dax-stock-dashboard
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

## Tech stack

Python · pandas · NumPy · matplotlib · yfinance

## What I learned

- **Adjusted vs raw prices**: Raw closing prices drop on dividend and split dates even though investors lose nothing. I use adjusted close so that returns reflect what an investor actually earned.

- **Bad tickers**: In case of bad tickers yfinance doesn't raise an Error; it returns empty columns. I detect empty columns and then in case all tickers fail, a ValueError is raised along with the warning. Or else the failed tickers are dropped and the result is NOT cached along with a warning.

- **Caches can go stale**: I observed that cached prices differ slightly from fresh prices. Yahoo recalculates adjusted prices over time, so a saved copy slowly drifts from the source. A cache trades freshness for speed. In production, one must introduce an expiry to the cached data.

## Roadmap

- [x] Project setup
- [x] Data exploration (yfinance data format, adjusted prices, missing values)
- [x] Data loader with CSV caching
- [ ] Analysis functions
- [ ] Charts and summary output → **v1.0**
- [ ] Correlation heatmap, Sharpe ratio, SQLite storage, REST API (FastAPI), pytest tests → **v1.1**

## Disclaimer

For learning purposes only. Not investment advice. Price data comes from Yahoo Finance and may contain errors.

## License

See [LICENSE](LICENSE).