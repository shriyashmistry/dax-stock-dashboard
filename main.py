from src.data_loader import get_prices


tickers = ["SAP.DE", "SIE.DE", "ALV.DE", "DTE.DE", "MRK.DE"]
tickers1 = ["SAPP.DE", "SIEE.DE"]
dax_prices = get_prices(tickers, "2023-01-01", "2023-02-01")
print(dax_prices.head())
print(dax_prices.shape)
