import ta


def ema20(close):
    return ta.trend.ema_indicator(close, window=20)


def ema50(close):
    return ta.trend.ema_indicator(close, window=50)


def ema100(close):
    return ta.trend.ema_indicator(close, window=100)


def ema200(close):
    return ta.trend.ema_indicator(close, window=200)


def rsi(close):
    return ta.momentum.rsi(close, window=14)


def macd(close):
    return ta.trend.macd(close)


def atr(high, low, close):
    return ta.volatility.average_true_range(
        high,
        low,
        close,
        window=14
    )
