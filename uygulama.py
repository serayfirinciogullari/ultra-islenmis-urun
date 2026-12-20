"""
Bu paketli ürün ultra-işlenmiş mi?
Streamlit uygulaması. Model defterde eğitildi ve model.joblib olarak kaydedildi.
Seçilebilen ürünlerin hepsi test verisinden: model bu ürünleri eğitimde hiç görmedi.
"""
import json
from html import escape
from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

KLASOR = Path(__file__).parent
BESINLER = {
    "energy-kcal_100g": ("Enerji", "kcal", False),
    "fat_100g": ("Yağ", "g", False),
    "saturated-fat_100g": ("Doymuş yağ", "g", True),
    "carbohydrates_100g": ("Karbonhidrat", "g", False),
    "sugars_100g": ("Şeker", "g", True),
    "fiber_100g": ("Lif", "g", False),
    "proteins_100g": ("Protein", "g", False),
    "salt_100g": ("Tuz", "g", False),
}
KARSILASTIR = ["sugars_100g", "salt_100g", "carbohydrates_100g", "fat_100g", "fiber_100g"]
KATEGORI_TR = {"Alcoholic beverages": "Alkollü içecekler", "Baby foods": "Bebek gıdaları", "Beverages": "İçecekler",
               "Cereals and potatoes": "Tahıllar ve patates", "Composite foods": "Hazır yemekler",
               "Fat and sauces": "Yağlar ve soslar", "Fish Meat Eggs": "Et, balık, yumurta",
               "Fruits and vegetables": "Meyve ve sebze", "Milk and dairy products": "Süt ürünleri",
               "Salty snacks": "Tuzlu atıştırmalık", "Sugary snacks": "Tatlı atıştırmalık", "unknown": "Kategori girilmemiş"}
NOVA_ACIKLAMA = {1: "NOVA 1 · işlenmemiş ya da az işlenmiş", 2: "NOVA 2 · işlenmiş mutfak malzemesi",
                 3: "NOVA 3 · işlenmiş gıda", 4: "NOVA 4 · ultra-işlenmiş"}
ORNEKLER = {"3033491325243": "“Doğal” yoğurt",
            "3380390081405": "Organik müsli",
            "9344962002155": "Protein yoğurdu"}
KIRMIZI, GRI, MUREKKEP, SOLUK, KAGIT, CIZGI = "#C4452D", "#A79B8C", "#221E1A", "#6A6158", "#F4EFE6", "#D6CCBD"


def sayi(deger, ondalik=1):
    return f"{deger:.{ondalik}f}".replace(".", ",")


st.set_page_config(page_title="Ultra-işlenmiş mi?", page_icon="🥫", layout="wide")


@st.cache_resource
def model_yukle():
    return joblib.load(KLASOR / "model.joblib")


@st.cache_data
def bilgileri_yukle():
    """Model adını, test sonuçlarını ve seçilebilecek test ürünlerini dosyadan okur."""
    with open(KLASOR / "uygulama_bilgisi.json", encoding="utf-8") as f:
        bilgi = json.load(f)
    tablo = pd.read_csv(KLASOR / "test_urunleri.csv", dtype={"code": str})
    tablo["iddialar"] = tablo["iddialar"].fillna("")
    tablo["product_name"] = tablo["product_name"].str.strip().str.strip("\"'*.-_ ")
    tablo = tablo[tablo["product_name"].str.len() > 1].copy()
    tablo["kategori_tr"] = tablo["pnns_groups_1"].map(KATEGORI_TR)
    marka = tablo["brands"].fillna("").str.split(",").str[0].str.strip()
    tablo["etiket"] = tablo["product_name"] + marka.where(marka == "", " · " + marka)
    tablo["etiket"] = tablo["etiket"] + "  (" + tablo["code"] + ")"
    return bilgi, tablo.sort_values("etiket", key=lambda s: s.str.lower()).reset_index(drop=True)


model = model_yukle()
bilgi, urunler = bilgileri_yukle()
EMIN_ALT, EMIN_UST = bilgi["emin_alt"], bilgi["emin_ust"]

st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400..700&family=Newsreader:ital,opsz,wght@0,6..72,400..600;1,6..72,400&display=swap');
html, body, .stApp, .stMarkdown, p, li, label, input, button, [data-baseweb="select"] * {{font-family: 'Instrument Sans', sans-serif;}}
.stApp {{background: {KAGIT};}}
.block-container {{max-width: 1180px; padding-top: 2.2rem; padding-bottom: 3rem;}}
header[data-testid="stHeader"] {{background: transparent;}}
.ust-satir {{display:flex; justify-content:space-between; font-size:0.95rem; color:{SOLUK}; padding-bottom:0.5rem; border-bottom:3px solid {MUREKKEP};}}
.ust-satir b {{color:{MUREKKEP}; font-weight:600;}}
h1.baslik {{font-family:'Newsreader', serif; font-weight:500; font-size:3.6rem; line-height:1.02; letter-spacing:-0.02em; color:{MUREKKEP}; margin:1.6rem 0 0.6rem 0; padding:0;}}
p.spot {{font-family:'Newsreader', serif; font-style:italic; font-size:1.35rem; color:{SOLUK}; margin:0 0 1.6rem 0; max-width:760px; line-height:1.4;}}
.bolum {{font-size:0.8rem; letter-spacing:0.04em; font-weight:600; color:{SOLUK}; border-top:1px solid {MUREKKEP}; padding-top:0.45rem; margin:0.2rem 0 0.8rem 0;}}
.urun-adi {{font-family:'Newsreader', serif !important; font-size:2.1rem !important; line-height:1.1; font-weight:500; color:{MUREKKEP}; margin:0;}}
.urun-alt {{color:{SOLUK}; font-size:0.95rem !important; margin:0.35rem 0 0.9rem 0;}}
.rozet {{display:inline-block; border:1px solid {MUREKKEP}; padding:0.12rem 0.55rem; margin:0 0.35rem 0.35rem 0; font-size:0.85rem; background:#FBF8F2;}}
.iddia-yok {{color:{SOLUK}; font-size:0.9rem; font-style:italic;}}
.etiket-kutu {{border:2px solid {MUREKKEP}; background:#FBF8F2; padding:0.7rem 1rem 0.5rem 1rem; margin-top:0.9rem;}}
.etiket-kutu .et-bas {{font-family:'Newsreader', serif; font-weight:600; font-size:1.5rem; border-bottom:7px solid {MUREKKEP}; padding-bottom:0.15rem;}}
.etiket-kutu .et-not {{font-size:0.85rem; color:{SOLUK}; padding:0.25rem 0; border-bottom:2px solid {MUREKKEP};}}
.etiket-kutu table, .kars table {{border:none !important; margin:0;}}
.etiket-kutu table {{width:100%; border-collapse:collapse;}}
.etiket-kutu td {{border:none !important; border-bottom:1px solid {CIZGI} !important; padding:0.32rem 0; font-size:1rem;}}
.etiket-kutu tr:last-child td {{border-bottom:none;}}
.etiket-kutu td.sag {{text-align:right; font-weight:600; font-variant-numeric:tabular-nums;}}
.karar {{font-family:'Newsreader', serif !important; font-size:2.5rem !important; line-height:1.05; font-weight:500; margin:0 0 0.4rem 0;}}
.karar-alt {{font-size:1.05rem; color:{MUREKKEP}; line-height:1.45; margin-bottom:1.1rem;}}
.olcek {{position:relative; height:46px; margin:0.4rem 0 0.2rem 0;}}
.olcek .bolge {{position:absolute; top:14px; height:16px;}}
.olcek .isaret {{position:absolute; top:4px; width:3px; height:36px; background:{MUREKKEP}; transform:translateX(-1.5px);}}
.olcek-yazi {{display:flex; justify-content:space-between; font-size:0.8rem; color:{SOLUK};}}
.kars table {{width:100%; border-collapse:collapse; font-size:0.95rem;}}
.kars th {{border:none !important; border-bottom:1px solid {MUREKKEP} !important; background:transparent !important; text-align:right; white-space:nowrap; padding-left:0.8rem !important; font-weight:500; color:{SOLUK}; font-size:0.8rem; border-bottom:1px solid {MUREKKEP}; padding:0.3rem 0;}}
.kars th:first-child {{text-align:left;}}
.kars td {{border:none !important; border-bottom:1px solid {CIZGI} !important; padding-left:0.8rem !important; white-space:nowrap; text-align:right; font-variant-numeric:tabular-nums;}}
.kars td:first-child {{text-align:left;}}
.kars td.bu {{font-weight:700;}}
.dipnot {{font-family:'Newsreader', serif; font-style:italic; color:{SOLUK}; font-size:0.98rem; margin-top:0.5rem;}}
.gercek {{border-left:4px solid {MUREKKEP}; padding:0.5rem 0.9rem; background:#FBF8F2; margin-top:0.4rem; font-size:1rem;}}
.alt-bilgi {{border-top:1px solid {MUREKKEP}; margin-top:2.5rem; padding-top:0.6rem; color:{SOLUK}; font-size:0.88rem; display:flex; justify-content:space-between; gap:1rem; flex-wrap:wrap;}}
div[data-testid="stButton"] button {{border-radius:0; border:1px solid {MUREKKEP}; background:#FBF8F2; color:{MUREKKEP};}}
div[data-testid="stButton"] button:hover {{border-color:{KIRMIZI}; color:{KIRMIZI};}}
div[data-baseweb="select"] > div {{border-radius:0; background:#FBF8F2; border-color:{MUREKKEP};}}
</style>
""", unsafe_allow_html=True)

st.markdown(f"<div class='ust-satir'><b>Bu paketli ürün ultra-işlenmiş mi?</b>"
            f"<span>Makine Öğrenmesi · Dönem Projesi · Seray Fırıncıoğulları</span></div>", unsafe_allow_html=True)
st.markdown("<h1 class='baslik'>Ambalajın söylemediğini söyleyen model</h1>", unsafe_allow_html=True)
st.markdown("<p class='spot'>Model sadece ambalajın arkasındaki besin tablosuna ve ürünün kategorisine bakıyor, "
            "malzeme listesini görmüyor. Listedeki ürünlerin hiçbirini eğitimde görmedi.</p>", unsafe_allow_html=True)

# ---------------------------------------------------------------- ürün seçimi
st.markdown("<div class='bolum'>1 · Bir ürün seç</div>", unsafe_allow_html=True)
if "secili_kod" not in st.session_state:
    st.session_state["secili_kod"] = next(iter(ORNEKLER))

ornek_sutunlar = st.columns([1.1, 1.1, 1.2, 0.9, 1.9])
for sutun, (kod, ad) in zip(ornek_sutunlar, ORNEKLER.items()):
    if kod in set(urunler["code"]) and sutun.button(ad, use_container_width=True):
        st.session_state["secili_kod"] = kod
if ornek_sutunlar[3].button("Rastgele", use_container_width=True):
    st.session_state["secili_kod"] = urunler["code"].sample(1).iloc[0]
sadece_iddiali = ornek_sutunlar[4].toggle("Sadece iddialı ürünler",
                                          help="Ambalajında organik, doğal / katkısız, şeker ilavesiz, light, "
                                               "yüksek protein / lif ya da glutensiz yazan ürünler")

liste = urunler[urunler["iddialar"] != ""] if sadece_iddiali else urunler
if st.session_state["secili_kod"] not in set(liste["code"]):
    st.session_state["secili_kod"] = liste["code"].iloc[0]
etiketler = liste["etiket"].tolist()
kodlar = liste["code"].tolist()
secim = st.selectbox(f"Ya da listeden ara: ürün adı ya da marka yaz ({len(liste):,} test ürünü)".replace(",", "."),
                     etiketler, index=kodlar.index(st.session_state["secili_kod"]))
st.session_state["secili_kod"] = kodlar[etiketler.index(secim)]

urun = liste.iloc[etiketler.index(secim)]
girdi = pd.DataFrame([urun[list(BESINLER) + ["pnns_groups_1"]]])
olasilik = float(model.predict_proba(girdi)[0, 1])

# ---------------------------------------------------------------- ambalaj ve sonuç
st.write("")
sol, sag = st.columns([1, 1.1], gap="large")

with sol:
    st.markdown("<div class='bolum'>2 · Ambalaj</div>", unsafe_allow_html=True)
    marka = urun["brands"] if pd.notna(urun["brands"]) else "Markası girilmemiş"
    st.markdown(f"<div class='urun-adi'>{escape(urun['product_name'])}</div>"
                f"<div class='urun-alt'>{escape(str(marka))} · {urun['kategori_tr']} · barkod {urun['code']}</div>",
                unsafe_allow_html=True)
    if urun["iddialar"]:
        rozetler = "".join(f"<span class='rozet'>{escape(i)}</span>" for i in urun["iddialar"].split("; "))
        st.markdown(f"<div><span class='iddia-yok' style='font-style:normal'>Ön yüzde: </span>{rozetler}</div>",
                    unsafe_allow_html=True)
    else:
        st.markdown("<div class='iddia-yok'>Ön yüzde sağlıklı bir iddia yok.</div>", unsafe_allow_html=True)
    satirlar = ""
    for sutun, (ad, birim, alt) in BESINLER.items():
        deger = urun[sutun]
        yazi = "girilmemiş*" if pd.isna(deger) else f"{sayi(deger)} {birim}"
        girinti = "padding-left:1.1rem; color:#4A433C;" if alt else ""
        satirlar += f"<tr><td style='{girinti}'>{ad}</td><td class='sag'>{yazi}</td></tr>"
    st.markdown(f"<div class='etiket-kutu'><div class='et-bas'>Besin değerleri</div>"
                f"<div class='et-not'>100 g başına</div><table>{satirlar}</table></div>", unsafe_allow_html=True)
    if urun[list(BESINLER)].isna().any():
        st.markdown("<p class='dipnot'>* Girilmemiş değerleri model, eğitim verisinin ortancasıyla dolduruyor.</p>",
                    unsafe_allow_html=True)

with sag:
    st.markdown("<div class='bolum'>3 · Modelin tahmini</div>", unsafe_allow_html=True)
    emin = olasilik <= EMIN_ALT or olasilik >= EMIN_UST
    if olasilik >= EMIN_UST:
        karar, renk = "Büyük ihtimalle ultra-işlenmiş", KIRMIZI
    elif olasilik >= 0.5:
        karar, renk = "Ultra-işlenmiş olabilir", KIRMIZI
    elif olasilik > EMIN_ALT:
        karar, renk = "Ultra-işlenmemiş olabilir", MUREKKEP
    else:
        karar, renk = "Büyük ihtimalle ultra-işlenmiş değil", MUREKKEP
    if emin:
        aciklama = (f"Model emin. Bu kadar emin olduğu test ürünlerinin "
                    f"<b>%{100 * bilgi['emin_dogruluk']:.0f}</b>'ını doğru bildi.")
    else:
        aciklama = (f"Model kararsız. Bu aralıktaki test ürünlerinin ancak "
                    f"<b>%{100 * bilgi['kararsiz_dogruluk']:.0f}</b>'ini doğru bildi; sonuca temkinli bak.")
    st.markdown(f"<div class='karar' style='color:{renk}'>{karar}</div>"
                f"<div class='karar-alt'>Ultra-işlenmiş olma olasılığı <b>%{100 * olasilik:.0f}</b>. {aciklama}</div>",
                unsafe_allow_html=True)
    st.markdown(f"""
    <div class='olcek'>
      <div class='bolge' style='left:0; width:{100 * EMIN_ALT}%; background:{GRI};'></div>
      <div class='bolge' style='left:{100 * EMIN_ALT}%; width:{100 * (EMIN_UST - EMIN_ALT)}%; background:{CIZGI};'></div>
      <div class='bolge' style='left:{100 * EMIN_UST}%; width:{100 * (1 - EMIN_UST)}%; background:{KIRMIZI};'></div>
      <div class='isaret' style='left:{100 * olasilik}%;'></div>
    </div>
    <div class='olcek-yazi'><span>emin: değil</span><span>kararsız</span><span>emin: ultra-işlenmiş</span></div>
    """, unsafe_allow_html=True)

    st.write("")
    st.markdown("<div class='bolum'>Bu ürün diğerlerine göre</div>", unsafe_allow_html=True)
    satirlar = ""
    for sutun in KARSILASTIR:
        ad, birim, _ = BESINLER[sutun]
        deger = urun[sutun]
        bu = "-" if pd.isna(deger) else sayi(deger)
        satirlar += (f"<tr><td>{ad} ({birim})</td><td class='bu'>{bu}</td>"
                     f"<td style='color:{KIRMIZI}'>{sayi(bilgi['ortanca_ultra'][sutun])}</td>"
                     f"<td>{sayi(bilgi['ortanca_ultra_degil'][sutun])}</td></tr>")
    st.markdown(f"<div class='kars'><table><tr><th>100 g'da</th><th>Bu ürün</th><th>Ultra-işlenmişler</th>"
                f"<th>Diğerleri</th></tr>{satirlar}</table></div>"
                f"<p class='dipnot'>Ultra-işlenmişler ve diğerleri: eğitim verisindeki ortanca (ortadaki) değer. Model tek bir satıra değil, hepsine ve kategoriye birlikte bakıyor.</p>",
                unsafe_allow_html=True)

    st.write("")
    if st.toggle("Gerçek cevabı göster", key=f"cevap_{urun['code']}"):
        gercek = int(urun["nova_group"])
        dogru = int(olasilik >= 0.5) == int(urun["ultra_islenmis"])
        sonuc = "Model doğru bildi." if dogru else "Model yanıldı."
        ek = ""
        if urun["iddialar"] and gercek == 4:
            ek = "<br>Ön yüzde sağlıklı bir iddia var, ama ürün ultra-işlenmiş."
        st.markdown(f"<div class='gercek'>Open Food Facts'e göre <b>{NOVA_ACIKLAMA[gercek]}</b>. {sonuc}{ek}</div>",
                    unsafe_allow_html=True)

t = bilgi["test"]
st.markdown(f"<div class='alt-bilgi'><span>Model: {bilgi['model_adi']} · test verisinde doğruluk "
            f"%{sayi(100 * t['Doğruluk'])}, F1 {sayi(t['F1'], 2)}</span>"
            f"<span>Veri: Open Food Facts (ODbL)</span></div>", unsafe_allow_html=True)
