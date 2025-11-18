from datetime import date
from data_loading import fetch_data
from strategies import sma_apply, rsi_apply
from visualizations import price_and_indicators, cumulative_returns

ticker = "BTC-USD"
start_date = date(2023, 1, 1)
end_date = date.today()

data = fetch_data(ticker, start_date, end_date)

print(data.head(10))

data_sma = sma_apply(data.copy())
data_rsi = rsi_apply(data.copy())

price_and_indicators(data_sma, ticker, indicators=["SMA50", "SMA200"])
price_and_indicators(data_rsi, ticker, indicators=["RSI"])
