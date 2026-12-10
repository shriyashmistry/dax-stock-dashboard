# dax-stock-dashboard

A Python tool that downloads DAX stock prices, analyzes returns and risk, and visualizes the results.

> 🚧 **Work in progress.** Version 1.0 (terminal program with charts) is in development.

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

## Roadmap

- [x] Project setup
- [x] Data exploration (yfinance data format, adjusted prices, missing values)
- [ ] Data loader with CSV caching
- [ ] Analysis functions
- [ ] Charts and summary output → **v1.0**
- [ ] Correlation heatmap, Sharpe ratio, SQLite storage, REST API (FastAPI), pytest tests → **v1.1**

## Disclaimer

For learning purposes only. Not investment advice. Price data comes from Yahoo Finance and may contain errors.

## License

See [LICENSE](LICENSE).