import matplotlib.pyplot as plt


def price_and_indicators(data, ticker, indicators=None):
    plt.figure(figsize=(14, 7))
    plt.plot(data["Close"], label="Close Price", alpha=0.75)
    if indicators:
        for ind in indicators:
            if ind in data:
                plt.plot(data[ind], label=ind, alpha=0.75)
    plt.title(f"{ticker} Price with Indicators")
    plt.legend()
    plt.show()


def cumulative_returns(data, ticker):
    plt.figure(fsize=(14, 7))
    plt.plot(data["Cumulative Market Return"], label="Market Return", alpha=0.75)
    plt.plot(data["Cumulative Strategy Return"], label="Strategy Return", alpha=0.75)
    plt.title("Cumulative Returns")
    plt.legend()
    plt.show()
