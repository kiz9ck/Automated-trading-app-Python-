import yfinance as yf
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from datetime import date

# parameters
ticker = "SOL-USD"
start_date = date(2002, 1, 1)
end_date = date.today()

# fetch data from yf
data = yf.download(ticker, start=start_date, end=end_date)

# display first row
print(data.head())

# calculate SMA
short_window = 50
long_window = 200

data['SMA50'] = data['Close'].rolling(window=short_window).mean()
data['SMA200'] = data['Close'].rolling(window=long_window).mean()

data['Signal'] = 0 
data.loc[data['SMA50'] > data['SMA200'], 'Signal'] = 1
data.loc[data['SMA50'] < data['SMA200'], 'Signal'] = -1

data['Position'] = data['Signal'].shift(1)
data['Daily Return'] = data['Close'].pct_change()
data['Strategy Return'] = data['Position'] * data['Daily Return']

data['Cumulative Market Return'] = (1+data['Daily Return']).cumprod()
data['Cumulative Strategy Return'] = (1+data['Strategy Return']).cumprod()

#visualize data
#Plot Stock Price and SMAs
plt.figure(figsize=(14,7))
plt.plot(data["Close"], label="Close Price", alpha=0.75)
plt.plot(data["SMA50"], label="SMA50", alpha=0.75)
plt.plot(data["SMA200"], label="SMA200", alpha=0.75)
plt.title(f"{ticker} Price and Moving Averages")
plt.legend()
plt.show()

#Plot Cumulative Returns 
plt.figure(figsize=(14,7))
plt.plot(data["Cumulative Market Return"], label="Market Return", alpha=0.75)
plt.plot(data["Cumulative Strategy Return"], label="Strategy Return, alpha=0.75")
plt.title("Cumulative Returns")
plt.legend()
plt.show()