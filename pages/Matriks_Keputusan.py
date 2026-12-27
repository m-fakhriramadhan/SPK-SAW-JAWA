import streamlit as st
import pandas as pd
from styles.load_style import load_global_style

st.set_page_config(
    page_title="Matriks Keputusan",
    page_icon="📊",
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
    margin-top: 20px;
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

.quality-card {
    background: #FFFFFF;
    border: 1px solid #DCE7E8;
    border-radius: 14px;
    padding: 18px;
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

    # Konversi seluruh kriteria menjadi angka
    for kolom in ["C1", "C2", "C3", "C4", "C5"]:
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
📊 Matriks Keputusan
</div>
<div class="page-subtitle">
Matriks nilai awal 119 kabupaten/kota
berdasarkan lima kriteria penelitian.
</div>
""", unsafe_allow_html=True)

st.divider()


# ==================================================
# RINGKASAN
# ==================================================

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(f"""
<div class="info-card">
<div class="info-label">Total Alternatif</div>
<div class="info-value">{len(df)}</div>
</div>
""", unsafe_allow_html=True)

with col2:
    st.markdown(f"""
<div class="info-card">
<div class="info-label">Total Kriteria</div>
<div class="info-value">5</div>
</div>
""", unsafe_allow_html=True)

with col3:
    st.markdown("""
<div class="info-card">
<div class="info-label">Jenis Kriteria</div>
<div class="info-value">Benefit</div>
</div>
""", unsafe_allow_html=True)


# ==================================================
# TABEL MATRIKS
# ==================================================

st.markdown("""
<div class="section-title">
Tabel Matriks Keputusan (X)
</div>
""", unsafe_allow_html=True)

kolom_tabel = [
    "Kode", "Alternatif", "Provinsi",
    "C1", "C2", "C3", "C4", "C5"
]

st.dataframe(
    df[kolom_tabel],
    use_container_width=True,
    hide_index=True,
    height=500
)

st.caption(
    f"Total data: {len(df)} alternatif | "
    "Seluruh nilai merupakan data awal sebelum normalisasi."
)


# ==================================================
# PEMERIKSAAN KUALITAS DATA
# ==================================================

st.divider()

st.markdown("""
<div class="section-title">
Pemeriksaan Kualitas Data
</div>
""", unsafe_allow_html=True)

kolom_kriteria = ["C1", "C2", "C3", "C4", "C5"]

jumlah_kosong = df[kolom_kriteria].isna().sum()
jumlah_negatif = (df[kolom_kriteria] < 0).sum()

col1, col2 = st.columns(2)

with col1:
    st.markdown("**Nilai Kosong**")
    st.dataframe(
        jumlah_kosong.rename("Jumlah").to_frame(),
        use_container_width=True
    )

with col2:
    st.markdown("**Nilai Negatif**")
    st.dataframe(
        jumlah_negatif.rename("Jumlah").to_frame(),
        use_container_width=True
    )

if jumlah_kosong.sum() == 0:
    st.success("Semua nilai kriteria terisi.")

if jumlah_negatif.sum() > 0:
    st.warning(
        "Nilai negatif ditemukan. Nilai tersebut "
        "dipertahankan sesuai data asli."
    )
