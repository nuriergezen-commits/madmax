import yfinance as yf
import pandas as pd

from indicators import (
    ema20,
    ema50,
    ema100,
    ema200,
    rsi,
    macd,
)

from score import hesapla


def analiz_et(hisse):

    try:

        veri = yf.download(
            hisse,
            period="2y",
            interval="1d",
            auto_adjust=False,
            progress=False
        )

        if veri.empty:
            return None

        close = veri["Close"].squeeze()

        e20 = ema20(close)
        e50 = ema50(close)
        e100 = ema100(close)
        e200 = ema200(close)

        r = rsi(close)

        m = macd(close)

        fiyat = float(close.iloc[-1])

        ema20_son = float(e20.iloc[-1])
        ema50_son = float(e50.iloc[-1])
        ema100_son = float(e100.iloc[-1])
        ema200_son = float(e200.iloc[-1])

        rsi_son = float(r.iloc[-1])

        macd_son = float(m.iloc[-1])

        puan = hesapla(
            fiyat,
            ema20_son,
            ema50_son,
            rsi_son,
            macd_son
        )

        if puan >= 80:

            sinyal = "🟢 GÜÇLÜ AL"

        elif puan >= 60:

            sinyal = "🟢 AL"

        elif puan >= 40:

            sinyal = "🟡 BEKLE"

        else:

            sinyal = "🔴 SAT"

        return {

            "Hisse": hisse,

            "Fiyat": round(fiyat,2),

            "EMA20": round(ema20_son,2),

            "EMA50": round(ema50_son,2),

            "EMA100": round(ema100_son,2),

            "EMA200": round(ema200_son,2),

            "RSI": round(rsi_son,2),

            "MACD": round(macd_son,4),

            "Puan": puan,

            "Sinyal": sinyal

        }

    except Exception as e:

        print(hisse, e)

        return None
    
    