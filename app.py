from risk import stop_hedef
import yfinance as yf

import streamlit as st
import pandas as pd

from scanner import analiz_et
from grafik import grafik_olustur

import pandas as pd

HISSELER = pd.read_csv("data/hisseler.csv")["Kod"].tolist()

st.set_page_config(
    page_title="BIST AI BOT PRO",
    page_icon="📈",
    layout="wide"
)

st.title("📈 BIST AI BOT PRO")

st.sidebar.header("Filtreler")

minimum_puan = st.sidebar.slider(
    "Minimum Puan",
    0,
    100,
    60
)

filtre = st.sidebar.radio(
    "Sinyal",
    [
        "Hepsi",
        "🟢 GÜÇLÜ AL",
        "🟢 AL",
        "🟡 BEKLE",
        "🔴 SAT"
    ]
)

sonuclar = []

bar = st.progress(0)

for i, hisse in enumerate(HISSELER):

    sonuc = analiz_et(hisse)

    if sonuc is not None:
        sonuclar.append(sonuc)

    bar.progress((i + 1) / len(HISSELER))

df = pd.DataFrame(sonuclar)

if not df.empty:

    df = df.sort_values("Puan", ascending=False)

    if filtre != "Hepsi":
        df = df[df["Sinyal"] == filtre]

    df = df[df["Puan"] >= minimum_puan]

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Toplam Hisse", len(df))

    c2.metric(
        "GÜÇLÜ AL",
        (df["Sinyal"] == "🟢 GÜÇLÜ AL").sum()
    )

    c3.metric(
        "AL",
        (df["Sinyal"] == "🟢 AL").sum()
    )

    c4.metric(
        "SAT",
        (df["Sinyal"] == "🔴 SAT").sum()
    )

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )
else:
    st.warning("Filtreye uygun hisse bulunamadı.")

    st.divider()

st.header("📈 Hisse Grafiği")

arama = st.text_input(
    "🔍 Hisse Ara",
    ""
)

if arama:

    filtreli = [
        h for h in HISSELER
        if arama.upper() in h
    ]

else:

    filtreli = HISSELER

secilen = st.selectbox(
    "Grafiğini görmek istediğiniz hisse",
    filtreli
)

fig = grafik_olustur(secilen)

st.write(type(fig))

if fig is None:
    st.error("Grafik oluşturulamadı.")
else:
    st.plotly_chart(fig, use_container_width=True)

veri = yf.download(
    secilen,
    period="2y",
    interval="1d",
    progress=False,
    auto_adjust=False
)

if not veri.empty:

    risk = stop_hedef(veri)

    st.subheader("🎯 İşlem Planı")

    c1, c2, c3, c4, c5 = st.columns(5)

    c1.metric("Fiyat", risk["fiyat"])
    c2.metric("Stop", risk["stop"])
    c3.metric("Hedef 1", risk["hedef1"])
    c4.metric("Hedef 2", risk["hedef2"])
    c5.metric("Risk / Ödül", f"1:{risk['oran']}")