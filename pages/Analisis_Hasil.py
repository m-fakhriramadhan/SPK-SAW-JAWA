import streamlit as st
import pandas as pd
import plotly.express as px
from styles.load_style import load_global_style

st.set_page_config(
    page_title="Analisis Hasil SAW",
    page_icon="📑",
    layout="wide"
)
load_global_style()

# ==================================================
# CSS - ARCTIC REFLECTION
# ==================================================

st.markdown("""
<style>
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1350px;
}

.stApp {
    background-color: #F4FCFB;
}

.page-title {
    color: #243C4C;
    font-size: 2.1rem;
    font-weight: 750;
    margin-bottom: 5px;
}

.page-subtitle {
    color: #698696;
    font-size: 15px;
    margin-bottom: 22px;
}

.section-title {
    color: #243C4C;
    font-size: 1.3rem;
    font-weight: 700;
    margin-top: 10px;
    margin-bottom: 15px;
}

.analysis-card {
    background: #FFFFFF;
    border: 1px solid #DCE7E8;
    border-top: 4px solid #5289AD;
    border-radius: 14px;
    padding: 22px;
    min-height: 190px;
    box-shadow: 0 3px 12px rgba(36, 60, 76, 0.04);
}

.analysis-label {
    color: #698696;
    font-size: 13px;
    font-weight: 600;
    margin-bottom: 8px;
}

.analysis-value {
    color: #5289AD;
    font-size: 27px;
    font-weight: 750;
    margin-bottom: 12px;
}

.analysis-name {
    color: #243C4C;
    font-size: 19px;
    font-weight: 700;
    margin-bottom: 5px;
}

.analysis-province {
    color: #698696;
    font-size: 14px;
    margin-bottom: 12px;
}

.analysis-rank {
    color: #243C4C;
    font-size: 13px;
    font-weight: 650;
}

.info-card {
    background: #FFFFFF;
    border: 1px solid #DCE7E8;
    border-radius: 12px;
    padding: 16px;
    box-shadow: 0 2px 8px rgba(36, 60, 76, 0.03);
}

div[data-testid="stMetric"] {
    background: #FFFFFF;
    border: 1px solid #DCE7E8;
    border-radius: 12px;
    padding: 16px;
}

div[data-testid="stMetricLabel"] {
    color: #698696;
}

div[data-testid="stMetricValue"] {
    color: #243C4C;
    font-weight: 700;
}

.stDataFrame {
    border: 1px solid #DCE7E8;
    border-radius: 10px;
}

.stButton > button {
    border-radius: 9px;
}

hr {
    border-color: #DCE7E8;
}
</style>
""", unsafe_allow_html=True)


# ==================================================
# MEMBACA DATASET
# ==================================================

@st.cache_data
def load_data():
    df = pd.read_excel(
        "data/dataset_pdrb_jawa.xlsx",
        header=2,
        skiprows=[3]
    )

    df = df.rename(columns={
        "No.": "No",
        "Kabupaten/Kota": "Alternatif",
        "PDRB per Kapita ADHB 2024": "C1",
        "Laju Pertumbuhan PDRB ADHK 2024": "C2",
        "PDRB Industri Pengolahan ADHK 2024": "C3",
        "PDRB Perdagangan Besar dan Eceran ADHK 2024": "C4",
        "PDRB Pertanian, Kehutanan, dan Perikanan ADHK 2024": "C5"
    })

    for c in ["C1", "C2", "C3", "C4", "C5"]:
        df[c] = pd.to_numeric(
            df[c].astype(str).str.replace(",", ""),
            errors="coerce"
        )

    df.insert(
        1,
        "Kode",
        ["A" + str(i) for i in range(1, len(df) + 1)]
    )

    return df


df = load_data()

kolom = ["C1", "C2", "C3", "C4", "C5"]

if df[kolom].isna().any().any():
    st.error("Dataset mengandung nilai kosong.")
    st.stop()


# ==================================================
# NORMALISASI SAW
# ==================================================

R = df[kolom].copy()

for c in ["C1", "C3", "C4", "C5"]:
    if df[c].max() == 0:
        st.error(f"Nilai maksimum {c} adalah nol.")
        st.stop()

    R[c] = df[c] / df[c].max()

if df["C2"].max() == df["C2"].min():
    st.error("Nilai minimum dan maksimum C2 sama.")
    st.stop()

R["C2"] = (
    (df["C2"] - df["C2"].min()) /
    (df["C2"].max() - df["C2"].min())
)


# ==================================================
# BOBOT
# ==================================================

bobot = {
    "C1": 0.25,
    "C2": 0.25,
    "C3": 0.20,
    "C4": 0.15,
    "C5": 0.15
}


# ==================================================
# MATRIKS TERBOBOT
# ==================================================

Y = R.copy()

for c in kolom:
    Y[c] = R[c] * bobot[c]


# ==================================================
# NILAI PREFERENSI
# ==================================================

hasil = df[["Kode", "Alternatif", "Provinsi"]].copy()
hasil["Vi"] = Y[kolom].sum(axis=1)

hasil = hasil.sort_values(
    "Vi",
    ascending=False
).reset_index(drop=True)

hasil.insert(
    0,
    "Peringkat",
    range(1, len(hasil) + 1)
)


# ==================================================
# HEADER
# ==================================================

st.markdown("""
<div class="page-title">
Analisis Hasil SAW
</div>
<div class="page-subtitle">
Analisis hasil pemeringkatan kondisi ekonomi 119 kabupaten/kota
di Pulau Jawa menggunakan metode Simple Additive Weighting.
</div>
""", unsafe_allow_html=True)

st.divider()


# ==================================================
# RINGKASAN STATISTIK
# ==================================================

st.markdown(
    '<div class="section-title">Ringkasan Hasil Perhitungan</div>',
    unsafe_allow_html=True
)

tertinggi = hasil.iloc[0]
terendah = hasil.iloc[-1]

rata_rata = hasil["Vi"].mean()
selisih = tertinggi["Vi"] - terendah["Vi"]

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Alternatif", len(hasil))
c2.metric("Nilai Vi Tertinggi", f"{tertinggi['Vi']:.6f}")
c3.metric("Nilai Vi Terendah", f"{terendah['Vi']:.6f}")
c4.metric("Rata-rata Vi", f"{rata_rata:.6f}")

st.divider()


# ==================================================
# ALTERNATIF TERBAIK DAN TERENDAH
# ==================================================

st.markdown(
    '<div class="section-title">Alternatif Terbaik dan Terendah</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)

with col1:
    st.markdown(f"""
<div class="analysis-card">
<div class="analysis-label">🏆 ALTERNATIF TERBAIK</div>
<div class="analysis-value">{tertinggi['Vi']:.6f}</div>
<div class="analysis-name">{tertinggi['Alternatif']}</div>
<div class="analysis-province">{tertinggi['Provinsi']}</div>
<div class="analysis-rank">Peringkat 1 dari {len(hasil)} alternatif</div>
</div>
""", unsafe_allow_html=True)

with col2:
    st.markdown(f"""
<div class="analysis-card">
<div class="analysis-label">📉 ALTERNATIF TERENDAH</div>
<div class="analysis-value">{terendah['Vi']:.6f}</div>
<div class="analysis-name">{terendah['Alternatif']}</div>
<div class="analysis-province">{terendah['Provinsi']}</div>
<div class="analysis-rank">Peringkat {len(hasil)} dari {len(hasil)} alternatif</div>
</div>
""", unsafe_allow_html=True)

st.divider()


# ==================================================
# DISTRIBUSI NILAI PREFERENSI
# ==================================================

st.markdown(
    '<div class="section-title">Distribusi Nilai Preferensi (Vi)</div>',
    unsafe_allow_html=True
)

st.caption(
    "Grafik menunjukkan sebaran nilai preferensi dari seluruh "
    "kabupaten/kota berdasarkan hasil perhitungan SAW."
)

fig_distribusi = px.histogram(
    hasil,
    x="Vi",
    nbins=15,
    title="Sebaran Nilai Preferensi 119 Kabupaten/Kota",
    labels={
        "Vi": "Nilai Preferensi (Vi)",
        "count": "Jumlah Kabupaten/Kota"
    },
    color_discrete_sequence=["#5289AD"]
)

fig_distribusi.update_layout(
    plot_bgcolor="#FFFFFF",
    paper_bgcolor="#FFFFFF",
    font_color="#243C4C",
    xaxis_title="Nilai Preferensi (Vi)",
    yaxis_title="Jumlah Kabupaten/Kota",
    bargap=0.08,
    margin=dict(l=20, r=20, t=60, b=20)
)

st.plotly_chart(
    fig_distribusi,
    use_container_width=True
)

nilai_median = hasil["Vi"].median()
nilai_rata = hasil["Vi"].mean()

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Nilai Median Vi",
        f"{nilai_median:.6f}"
    )

with col2:
    st.metric(
        "Nilai Rata-rata Vi",
        f"{nilai_rata:.6f}"
    )


# ==================================================
# KONTRIBUSI KRITERIA ALTERNATIF TERBAIK
# ==================================================

st.divider()

st.markdown(
    '<div class="section-title">Kontribusi Lima Kriteria terhadap Nilai Preferensi</div>',
    unsafe_allow_html=True
)

st.caption(
    f"Kontribusi setiap kriteria terhadap nilai Vi "
    f"alternatif terbaik: {tertinggi['Alternatif']}."
)

indeks_terbaik = df[
    df["Kode"] == tertinggi["Kode"]
].index[0]

kontribusi = Y.loc[indeks_terbaik, kolom]

data_kontribusi = pd.DataFrame({
    "Kriteria": [
        "C1 - PDRB per Kapita",
        "C2 - Pertumbuhan PDRB",
        "C3 - Industri Pengolahan",
        "C4 - Perdagangan",
        "C5 - Pertanian"
    ],
    "Kontribusi": kontribusi.values
})

fig_kriteria = px.bar(
    data_kontribusi.sort_values(
        "Kontribusi",
        ascending=True
    ),
    x="Kontribusi",
    y="Kriteria",
    orientation="h",
    text="Kontribusi",
    color="Kontribusi",
    color_continuous_scale=["#ACBCBF", "#5289AD"],
    title="Kontribusi Setiap Kriteria terhadap Nilai Vi"
)

fig_kriteria.update_traces(
    texttemplate="%{text:.6f}",
    textposition="outside"
)

fig_kriteria.update_layout(
    plot_bgcolor="#FFFFFF",
    paper_bgcolor="#FFFFFF",
    font_color="#243C4C",
    coloraxis_showscale=False,
    xaxis_title="Nilai Kontribusi",
    yaxis_title="Kriteria",
    margin=dict(l=20, r=50, t=60, b=20)
)

st.plotly_chart(
    fig_kriteria,
    use_container_width=True
)

st.markdown(
    '<div class="section-title">Rincian Kontribusi Kriteria</div>',
    unsafe_allow_html=True
)

st.dataframe(
    data_kontribusi,
    use_container_width=True,
    hide_index=True,
    column_config={
        "Kontribusi": st.column_config.NumberColumn(
            format="%.6f"
        )
    }
)

total_kontribusi = data_kontribusi["Kontribusi"].sum()

st.metric(
    "Total Kontribusi Lima Kriteria",
    f"{total_kontribusi:.6f}"
)


# ==================================================
# RATA-RATA BERDASARKAN PROVINSI
# ==================================================

st.divider()

st.markdown(
    '<div class="section-title">Analisis Berdasarkan Provinsi</div>',
    unsafe_allow_html=True
)

st.caption(
    "Perbandingan nilai preferensi berdasarkan rata-rata "
    "masing-masing provinsi."
)

rata_provinsi = (
    hasil.groupby("Provinsi")["Vi"]
    .agg(["mean", "min", "max", "count"])
    .reset_index()
    .sort_values("mean", ascending=False)
)

rata_provinsi = rata_provinsi.rename(columns={
    "mean": "Rata-rata Vi",
    "min": "Vi Terendah",
    "max": "Vi Tertinggi",
    "count": "Jumlah Wilayah"
})

fig_provinsi = px.bar(
    rata_provinsi,
    x="Provinsi",
    y="Rata-rata Vi",
    text="Rata-rata Vi",
    color="Rata-rata Vi",
    color_continuous_scale=["#ACBCBF", "#5289AD"],
    title="Rata-rata Nilai Preferensi per Provinsi"
)

fig_provinsi.update_traces(
    texttemplate="%{text:.4f}",
    textposition="outside"
)

fig_provinsi.update_layout(
    plot_bgcolor="#FFFFFF",
    paper_bgcolor="#FFFFFF",
    font_color="#243C4C",
    coloraxis_showscale=False,
    xaxis_title="Provinsi",
    yaxis_title="Rata-rata Vi",
    margin=dict(l=20, r=30, t=60, b=20)
)

st.plotly_chart(
    fig_provinsi,
    use_container_width=True
)

st.dataframe(
    rata_provinsi,
    use_container_width=True,
    hide_index=True,
    column_config={
        "Rata-rata Vi": st.column_config.NumberColumn(format="%.6f"),
        "Vi Terendah": st.column_config.NumberColumn(format="%.6f"),
        "Vi Tertinggi": st.column_config.NumberColumn(format="%.6f")
    }
)


# ==================================================
# INTERPRETASI
# ==================================================

prov_tertinggi = rata_provinsi.iloc[0]
prov_terendah = rata_provinsi.iloc[-1]

st.divider()

st.markdown(
    '<div class="section-title">Interpretasi Hasil</div>',
    unsafe_allow_html=True
)

st.markdown(f"""
Berdasarkan hasil perhitungan menggunakan metode **Simple Additive
Weighting (SAW)** terhadap {len(hasil)} kabupaten/kota di Pulau Jawa,
diperoleh hasil sebagai berikut:

1. Alternatif dengan nilai preferensi tertinggi adalah
   **{tertinggi['Alternatif']}**, Provinsi {tertinggi['Provinsi']},
   dengan nilai Vi sebesar **{tertinggi['Vi']:.6f}**.

2. Alternatif dengan nilai preferensi terendah adalah
   **{terendah['Alternatif']}**, Provinsi {terendah['Provinsi']},
   dengan nilai Vi sebesar **{terendah['Vi']:.6f}**.

3. Rata-rata nilai preferensi seluruh alternatif adalah
   **{rata_rata:.6f}**.

4. Berdasarkan rata-rata nilai Vi per provinsi, posisi tertinggi
   ditempati oleh **{prov_tertinggi['Provinsi']}**
   dengan rata-rata **{prov_tertinggi['Rata-rata Vi']:.6f}**,
   sedangkan posisi terendah ditempati oleh
   **{prov_terendah['Provinsi']}**
   dengan rata-rata **{prov_terendah['Rata-rata Vi']:.6f}**.
""")

st.info(
    "Nilai preferensi digunakan untuk menentukan urutan prioritas "
    "berdasarkan lima kriteria dan bobot yang telah ditetapkan. "
    "Peringkat merupakan hasil model SAW, bukan penilaian menyeluruh "
    "terhadap seluruh aspek kesejahteraan masyarakat."
)


# ==================================================
# TABEL TOP 10
# ==================================================

st.divider()

st.markdown(
    '<div class="section-title">Sepuluh Alternatif Teratas</div>',
    unsafe_allow_html=True
)

st.caption(
    "Berikut sepuluh kabupaten/kota dengan nilai preferensi "
    "tertinggi berdasarkan perhitungan SAW."
)

st.dataframe(
    hasil.head(10),
    use_container_width=True,
    hide_index=True,
    column_config={
        "Vi": st.column_config.NumberColumn(format="%.6f")
    }
)
