def apply(data, period=14, upper=70, lower=30):
    delta = data["Close"].diff()
    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)
    avg_gain = gain.rolling(window=period).mean()
    avg_loss = loss.rolling(window=period).mean()
    rs = avg_gain / avg_loss
    data["RSI"] = 100 - (100 / (1 + rs))
    data["Signal"] = 0
    data.loc[data["RSI"] > upper, "Signal"] = -1
    data.loc[data["RSI"] < lower, "Signal"] = 1
    data["Position"] = data["Signal"].shift(1)
    data["Daily Return"] = data["Close"].pct_change()
    data["Strategy Return"] = data["Position"] * data["Daily Return"]
    data["Cumulative Strategy Return"] = (
        1 + data["Position"] * data["Strategy Return"]
    ).cumprod()
    return data
