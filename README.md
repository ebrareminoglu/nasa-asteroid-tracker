\# NASA Asteroit Takipçisi



NASA'nın NeoWs API'sinden Dünya'ya yaklaşan asteroitlerin verisini çekip

analiz eden ve tarayıcıda interaktif bir panelde gösteren Python projesi.



!\[Panel ekran görüntüsü](ekran.png)



\## Özellikler

\- Son 1-4 haftanın asteroit verisini NASA API'sinden çeker

\- Günlük asteroit sayısı ve Dünya'ya en yakın 10 asteroit grafikleri

\- "Potansiyel tehlikeli" asteroitleri filtreleme

\- Özet kutuları: toplam sayı, en yakın mesafe, ortalama hız



\## Kullanılan teknolojiler

Python, requests, pandas, matplotlib, Streamlit



\## Kurulum

1\. Projeyi indir

2\. `pip install -r requirements.txt`

3\. `streamlit run app.py`



NASA API anahtarını https://api.nasa.gov adresinden ücretsiz alabilirsin.

Panelin sol kenar çubuğuna yapıştır (girmezsen DEMO\_KEY kullanılır).



\## Neler öğrendim

\- REST API'den JSON veri çekmek ve iç içe yapıyı pandas tablosuna çevirmek

\- Veri temizleme, analiz ve görselleştirme

\- Streamlit ile interaktif panel yapmak

\- API anahtarlarını kodda saklamamak

