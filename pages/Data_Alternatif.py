import streamlit as st
import pandas as pd
from styles.load_style import load_global_style

st.set_page_config(
    page_title="Data Alternatif",
    page_icon="📁",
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
    margin-bottom: 5px;
}

.page-subtitle {
    color: #698696;
    font-size: 15px;
    line-height: 1.7;
    margin-bottom: 25px;
}

.stat-card {
    background: #FFFFFF;
    border: 1px solid #DCE7E8;
    border-radius: 15px;
    padding: 20px;
    min-height: 110px;
    box-shadow: 0 3px 10px rgba(36, 60, 76, 0.04);
}

.stat-label {
    color: #698696;
    font-size: 14px;
}

.stat-value {
    color: #5289AD;
    font-size: 29px;
    font-weight: 700;
    margin-top: 8px;
}

.filter-card {
    background: #FFFFFF;
    border: 1px solid #DCE7E8;
    border-radius: 15px;
    padding: 20px;
}

.section-title {
    color: #243C4C;
    font-size: 21px;
    font-weight: 700;
    margin-top: 25px;
    margin-bottom: 10px;
}

div[data-testid="stDataFrame"] {
    border: 1px solid #DCE7E8;
    border-radius: 10px;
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

    for kolom in ["C1", "C3", "C4", "C5"]:
        df[kolom] = pd.to_numeric(
            df[kolom].astype(str).str.replace(",", "", regex=False),
            errors="coerce"
        )

    df.insert(
        1,
        "Kode",
        ["A" + str(i) for i in range(1, len(df) + 1)]
    )

    return df


df = load_data()


# ==================================================
# HEADER
# ==================================================

st.markdown("""
<div class="page-title">
📁 Data Alternatif
</div>
<div class="page-subtitle">
Kumpulan data 119 kabupaten/kota di Pulau Jawa
berdasarkan indikator PDRB tahun 2024.
</div>
""", unsafe_allow_html=True)


# ==================================================
# STATISTIK
# ==================================================

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(f"""
<div class="stat-card">
<div class="stat-label">Total Alternatif</div>
<div class="stat-value">{len(df)}</div>
</div>
""", unsafe_allow_html=True)

with col2:
    st.markdown(f"""
<div class="stat-card">
<div class="stat-label">Total Provinsi</div>
<div class="stat-value">{df["Provinsi"].nunique()}</div>
</div>
""", unsafe_allow_html=True)

with col3:
    st.markdown("""
<div class="stat-card">
<div class="stat-label">Total Kriteria</div>
<div class="stat-value">5</div>
</div>
""", unsafe_allow_html=True)


# ==================================================
# PENCARIAN DAN FILTER
# ==================================================

st.markdown("""
<div class="section-title">
🔎 Pencarian dan Filter Data
</div>
""", unsafe_allow_html=True)

with st.container(border=True):
    col1, col2 = st.columns(2)

    with col1:
        pencarian = st.text_input(
            "Cari Kabupaten/Kota",
            placeholder="Ketik nama wilayah..."
        )

    with col2:
        daftar_provinsi = ["Semua Provinsi"] + sorted(
            df["Provinsi"].dropna().unique().tolist()
        )

        provinsi = st.selectbox(
            "Pilih Provinsi",
            daftar_provinsi
        )


# ==================================================
# FILTER DATA
# ==================================================

hasil = df.copy()

if pencarian:
    hasil = hasil[
        hasil["Alternatif"].str.contains(
            pencarian,
            case=False,
            na=False
        )
    ]

if provinsi != "Semua Provinsi":
    hasil = hasil[hasil["Provinsi"] == provinsi]


# ==================================================
# TABEL DATA
# ==================================================

st.markdown("""
<div class="section-title">
📋 Tabel Data Kabupaten/Kota
</div>
""", unsafe_allow_html=True)

st.caption(
    f"Menampilkan {len(hasil)} dari {len(df)} alternatif."
)

st.dataframe(
    hasil,
    use_container_width=True,
    hide_index=True,
    height=480
)
