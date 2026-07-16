import streamlit as st
import plotly.graph_objects as go
import yfinance as yf
import ta
import pandas as pd


def grafik_olustur(hisse):

    try:
        veri = yf.download(
            hisse,
            period="2y",
            interval="1d",
            auto_adjust=False,
            progress=False,
            group_by="column"
        )

        if veri.empty:
            st.error("Veri indirilemedi.")
            return None

        # MultiIndex gelirse düzelt
        if isinstance(veri.columns, pd.MultiIndex):
            veri.columns = veri.columns.get_level_values(0)

        close = veri["Close"].astype(float)

        ema20 = ta.trend.ema_indicator(close, window=20)
        ema50 = ta.trend.ema_indicator(close, window=50)

        fig = go.Figure()

        fig.add_candlestick(
            x=veri.index,
            open=veri["Open"].astype(float),
            high=veri["High"].astype(float),
            low=veri["Low"].astype(float),
            close=veri["Close"].astype(float),
            name="Fiyat"
        )

        fig.add_scatter(
            x=veri.index,
            y=ema20,
            mode="lines",
            name="EMA20"
        )

        fig.add_scatter(
            x=veri.index,
            y=ema50,
            mode="lines",
            name="EMA50"
        )

        fig.update_layout(
            template="plotly_dark",
            height=650,
            xaxis_rangeslider_visible=False
        )

        return fig

    except Exception as e:
        st.exception(e)
        return None