def hesapla(fiyat, ema20, ema50, rsi, macd):

    puan = 0

    if ema20 > ema50:
        puan += 30

    if 50 < rsi < 70:
        puan += 20

    if macd > 0:
        puan += 20

    if fiyat > ema20:
        puan += 15

    if fiyat > ema50:
        puan += 15

    return puan
