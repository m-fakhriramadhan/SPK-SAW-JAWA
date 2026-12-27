import streamlit as st
import pandas as pd
from styles.load_style import load_global_style

st.set_page_config(
    page_title="Nilai Preferensi",
    page_icon="🧮",
    layout="wide"
)
load_global_style()

# ==================================================
# CSS - ARCTIC REFLECTION
# ==================================================

st.markdown("""
<style>
.stApp {
    background-color: #F4FCFB;
}

.block-container {
    max-width: 1350px;
    padding-top: 2rem;
    padding-bottom: 2.5rem;
}

.page-title {
    color: #243C4C;
    font-size: 2.25rem;
    font-weight: 700;
    line-height: 1.4;
}

.page-subtitle {
    color: #698696;
    font-size: 15px;
    line-height: 1.7;
    margin-bottom: 20px;
}

.section-title {
    color: #243C4C;
    font-size: 21px;
    font-weight: 700;
    margin-top: 15px;
    margin-bottom: 12px;
}

.info-card {
    background: #FFFFFF;
    border: 1px solid #DCE7E8;
    border-radius: 14px;
    padding: 20px;
    min-height: 110px;
    box-shadow: 0 3px 10px rgba(36, 60, 76, 0.04);
}

.info-label {
    color: #698696;
    font-size: 14px;
}

.info-value {
    color: #5289AD;
    font-size: 26px;
    font-weight: 700;
    margin-top: 8px;
}

.formula-card {
    background: #FFFFFF;
    border: 1px solid #DCE7E8;
    border-left: 5px solid #5289AD;
    border-radius: 14px;
    padding: 18px 22px;
}

.calculation-card {
    background: #FFFFFF;
    border: 1px solid #DCE7E8;
    border-radius: 14px;
    padding: 20px;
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
            df[c].astype(str).str.replace(",", "", regex=False),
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


# ==================================================
# VALIDASI DATA
# ==================================================

if df[kolom].isna().any().any():
    st.error("Dataset mengandung nilai kosong.")
    st.stop()


# ==================================================
# NORMALISASI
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
# BOBOT KRITERIA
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

for c in kolom:
    hasil[c] = Y[c]

hasil["Vi"] = Y[kolom].sum(axis=1)


# ==================================================
# HEADER
# ==================================================

st.markdown("""
<div class="page-title">
🧮 Nilai Preferensi (Vi)
</div>
<div class="page-subtitle">
Perhitungan nilai akhir setiap alternatif berdasarkan
penjumlahan seluruh nilai matriks terbobot.
</div>
""", unsafe_allow_html=True)

st.divider()


# ==================================================
# RINGKASAN NILAI PREFERENSI
# ==================================================

st.markdown("""
<div class="section-title">
Ringkasan Nilai Preferensi
</div>
""", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(f"""
<div class="info-card">
<div class="info-label">Jumlah Alternatif</div>
<div class="info-value">{len(hasil)}</div>
</div>
""", unsafe_allow_html=True)

with col2:
    st.markdown(f"""
<div class="info-card">
<div class="info-label">Nilai Vi Tertinggi</div>
<div class="info-value">{hasil['Vi'].max():.6f}</div>
</div>
""", unsafe_allow_html=True)

with col3:
    st.markdown(f"""
<div class="info-card">
<div class="info-label">Nilai Vi Terendah</div>
<div class="info-value">{hasil['Vi'].min():.6f}</div>
</div>
""", unsafe_allow_html=True)


# ==================================================
# RUMUS NILAI PREFERENSI
# ==================================================

st.divider()

st.markdown("""
<div class="section-title">
Rumus Nilai Preferensi
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="formula-card">
<div style="color:#698696; font-size:14px;">
Nilai preferensi diperoleh dengan menjumlahkan
seluruh nilai pada matriks terbobot setiap alternatif.
</div>
</div>
""", unsafe_allow_html=True)

st.latex(
    r"V_i=y_{i1}+y_{i2}+y_{i3}+y_{i4}+y_{i5}"
)


# ==================================================
# PENGURUTAN PERINGKAT
# ==================================================

hasil = hasil.sort_values(
    by="Vi",
    ascending=False
).reset_index(drop=True)

hasil.insert(0, "Peringkat", range(1, len(hasil) + 1))


# ==================================================
# TABEL NILAI PREFERENSI
# ==================================================

st.divider()

st.markdown("""
<div class="section-title">
Tabel Nilai Preferensi
</div>
""", unsafe_allow_html=True)

kolom_tampil = [
    "Peringkat", "Kode", "Alternatif",
    "Provinsi", "C1", "C2", "C3", "C4", "C5", "Vi"
]

format_kolom = {
    c: st.column_config.NumberColumn(format="%.6f")
    for c in ["C1", "C2", "C3", "C4", "C5", "Vi"]
}

tab1, tab2, tab3 = st.tabs([
    "🏆 Top 10",
    "📉 Bottom 10",
    "📋 Seluruh Alternatif"
])

with tab1:
    st.markdown("### 10 Alternatif dengan Nilai Vi Tertinggi")

    st.dataframe(
        hasil.head(10)[kolom_tampil],
        use_container_width=True,
        hide_index=True,
        column_config=format_kolom
    )

with tab2:
    st.markdown("### 10 Alternatif dengan Nilai Vi Terendah")

    st.dataframe(
        hasil.tail(10).sort_values(
            "Vi", ascending=True
        )[kolom_tampil],
        use_container_width=True,
        hide_index=True,
        column_config=format_kolom
    )

with tab3:
    st.markdown("### Seluruh 119 Alternatif")

    st.dataframe(
        hasil[kolom_tampil],
        use_container_width=True,
        hide_index=True,
        height=500,
        column_config=format_kolom
    )

st.caption(
    f"Total alternatif yang berhasil dihitung: {len(hasil)}"
)


# ==================================================
# CONTOH PERHITUNGAN
# ==================================================

st.divider()

st.markdown("""
<div class="section-title">
Contoh Perhitungan Nilai Preferensi
</div>
""", unsafe_allow_html=True)

with st.container(border=True):
    pilihan = st.selectbox(
        "Pilih alternatif",
        hasil["Kode"].tolist()
    )

    baris = hasil[hasil["Kode"] == pilihan].iloc[0]

    st.markdown(f"""
<div class="calculation-card">
<div style="color:#698696; font-size:14px;">
Alternatif yang dipilih
</div>
<div style="color:#243C4C; font-size:20px; font-weight:700;">
{baris['Kode']} - {baris['Alternatif']}
</div>
</div>
""", unsafe_allow_html=True)

    st.markdown("**Penjumlahan nilai terbobot:**")

    st.write(
        " + ".join(
            [f"{baris[c]:.6f}" for c in kolom]
        )
        + f" = **{baris['Vi']:.6f}**"
    )
