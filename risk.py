import ta


def stop_hedef(veri):

    close = veri["Close"].squeeze()
    high = veri["High"].squeeze()
    low = veri["Low"].squeeze()

    atr = ta.volatility.average_true_range(
        high,
        low,
        close,
        window=14
    )

    fiyat = float(close.iloc[-1])
    atr_son = float(atr.iloc[-1])

    stop = fiyat - atr_son * 2
    hedef1 = fiyat + atr_son * 2
    hedef2 = fiyat + atr_son * 4

    oran = (hedef2 - fiyat) / (fiyat - stop)

    return {
        "fiyat": round(fiyat, 2),
        "stop": round(stop, 2),
        "hedef1": round(hedef1, 2),
        "hedef2": round(hedef2, 2),
        "oran": round(oran, 2),
    }