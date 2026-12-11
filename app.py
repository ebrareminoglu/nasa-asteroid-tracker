import requests
import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st
from datetime import date, timedelta

st.set_page_config(page_title="Asteroit Takipçisi", page_icon="☄️", layout="wide")


@st.cache_data(ttl=3600)
def asteroitler_getir(baslangic,bitis,API_KEY):
    """Verilen tarih aralığı için asteroitleri tablo olarak döndürür"""
    url = "https://api.nasa.gov/neo/rest/v1/feed"
    parametreler = {"start_date": baslangic, "end_date": bitis, "api_key": API_KEY}

    cevap = requests.get(url, params=parametreler)
    cevap.raise_for_status()
    veri = cevap.json()

    satirlar = []
    for gun, asteroitler in veri["near_earth_objects"].items():
        for a in asteroitler:
            yaklasma = a["close_approach_data"][0]
            satirlar.append({
            "isim": a["name"],
            "tarih": yaklasma["close_approach_date"],
            "cap_min_m": a["estimated_diameter"]["meters"]["estimated_diameter_min"],
            "cap_max_m": a["estimated_diameter"]["meters"]["estimated_diameter_max"],
            "hiz_km_saat": float(yaklasma["relative_velocity"]["kilometers_per_hour"]),
            "mesafe_km": float(yaklasma["miss_distance"]["kilometers"]),
            "tehlikeli": a["is_potentially_hazardous_asteroid"],
            })
    return pd.DataFrame(satirlar)
st.title("☄️NASA Asteroit Takipçisi☄️") 
st.caption("Veri kaynağı: NASA NeoWs API")

# kenar çubuğu
API_KEY = st.sidebar.text_input("NASA API anahtarı", type="password")
if not API_KEY:
    API_KEY = "DEMO_KEY"
    st.sidebar.info("Anahtar girilmedi, DEMO_KEY kullanılıyor (limiti düşük).")
hafta_sayisi = st.sidebar.slider("Kaç haftalık veri ?",1,4,2)
sadece_tehlikeli = st.sidebar.checkbox("Sadece 'potansiyel tehlikeli' olanlar")

# çek veriyi 
son_gun = date.today() -timedelta(days=1)
tablolar = []
try:
    for hafta in range(hafta_sayisi):
        bitis = son_gun - timedelta(days=7*hafta)
        baslangic = bitis -timedelta(days=6)
        tablolar.append(asteroitler_getir(str(baslangic),str(bitis),API_KEY))
except requests.HTTPError as hata:
     st.error(f"NASA'dan veri alınamadı: {hata}")
     st.stop()

st.caption(f"Çekilen aralık: {son_gun - timedelta(days=7 * hafta_sayisi -1)} -> {son_gun}")
df = pd.concat(tablolar, ignore_index=True)
df["tarih"] = pd.to_datetime(df["tarih"])
df["ay_kati"] = (df["mesafe_km"] / 384400).round(1)

if sadece_tehlikeli:
    df = df[df["tehlikeli"]]

if df.empty:
    st.warning("Seçtiğin filtreyle gösterilecek asteroit yok")
    st.stop()

# özet kutucukalrııı
k1, k2, k3, k4 = st.columns(4)
k1.metric("Toplam asteroit", len(df))
k2.metric("Tehlikeli etiketli", int(df["tehlikeli"].sum()))
k3.metric("En yakın", df["ay_kati"].min())
k4.metric("Ortalama hız (km/saat)", round(df["hiz_km_saat"].mean()))

# garfikleerrrrr
sol, sag = st.columns(2)

with sol:
    st.subheader("Günlük asteroit sayısı")
    gunluk = df["tarih"].value_counts().sort_index()
    fig1, ax1 = plt.subplots(figsize=(6,3.5))
    ax1.plot(gunluk.index, gunluk.values, marker="o", color="steelblue")
    ax1.set_ylabel("Asteroit sayısı")
    ax1.tick_params(axis="x", rotation=45)
    ax1.grid(alpha=0.3)
    st.pyplot(fig1, use_container_width=False)

with sag:
    st.subheader("Dünya'ya en yakın 10 asteroit")
    en_yakin = df.nsmallest(10, "mesafe_km")
    renkler = en_yakin["tehlikeli"].map({True: "red", False: "steelblue"})
    fig2, ax2 = plt.subplots(figsize=(6,3.5))
    ax2.barh(en_yakin["isim"], en_yakin["ay_kati"], color=renkler)
    ax2.invert_yaxis()
    ax2.set_xlabel("Uzaklık(Ay mesafesi katı)")
    st.pyplot(fig2, use_container_width=False)

# tabloo
st.subheader("Tüm asteroitler")
st.dataframe(df.sort_values("mesafe_km"))