def apply(data, **kwargs):
    short_window = kwargs.get("short_window", 50)
    long_window = kwargs.get("long_window", 200)  # исправлено!
    data["SMA50"] = data["Close"].rolling(window=short_window).mean()
    data["SMA200"] = data["Close"].rolling(window=long_window).mean()
    data["Signal"] = 0
    data.loc[data["SMA50"] > data["SMA200"], "Signal"] = 1
    data.loc[data["SMA50"] < data["SMA200"], "Signal"] = -1
    data["Position"] = data["Signal"].shift(1)
    data["Daily Return"] = data["Close"].pct_change()
    data["Strategy Return"] = data["Position"] * data["Daily Return"]
    data["Cumulative Market Return"] = (1 + data["Daily Return"]).cumprod()
    data["Cumulative Strategy Return"] = (1 + data["Strategy Return"]).cumprod()
    return data
