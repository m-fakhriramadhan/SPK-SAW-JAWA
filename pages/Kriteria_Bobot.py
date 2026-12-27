import streamlit as st
import pandas as pd
from styles.load_style import load_global_style

st.set_page_config(
    page_title="Kriteria dan Bobot",
    page_icon="⚖️",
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
    margin-bottom: 15px;
}

.kriteria-card {
    background: #FFFFFF;
    border: 1px solid #DCE7E8;
    border-radius: 14px;
    padding: 20px;
    min-height: 150px;
    height: 100%;
    box-shadow: 0 3px 10px rgba(36, 60, 76, 0.04);
    transition: all 0.2s ease;
}

.kriteria-kode {
    color: #5289AD;
    font-size: 14px;
    font-weight: 700;
}

.kriteria-nama {
    color: #243C4C;
    font-size: 15px;
    font-weight: 600;
    line-height: 1.6;
    margin-top: 10px;
}

.kriteria-bobot {
    color: #5289AD;
    font-size: 26px;
    font-weight: 700;
    margin-top: 12px;
}

.total-card {
    background: #FFFFFF;
    border: 1px solid #DCE7E8;
    border-left: 5px solid #5289AD;
    border-radius: 14px;
    padding: 20px;
}
</style>
""", unsafe_allow_html=True)


# ==================================================
# HEADER
# ==================================================

st.markdown("""
<div class="page-title">
⚖️ Kriteria dan Bobot
</div>
<div class="page-subtitle">
Informasi kriteria dan bobot yang digunakan
dalam perhitungan metode SAW.
</div>
""", unsafe_allow_html=True)

st.divider()


# ==================================================
# DATA KRITERIA
# ==================================================

data = {
    "Kode": ["C1", "C2", "C3", "C4", "C5"],
    "Kriteria": [
        "PDRB per Kapita ADHB 2024",
        "Laju Pertumbuhan PDRB ADHK 2024",
        "PDRB Industri Pengolahan ADHK 2024",
        "PDRB Perdagangan Besar dan Eceran ADHK 2024",
        "PDRB Pertanian, Kehutanan, dan Perikanan ADHK 2024"
    ],
    "Bobot": [0.25, 0.25, 0.20, 0.15, 0.15]
}

df_kriteria = pd.DataFrame(data)


# ==================================================
# KARTU KRITERIA
# ==================================================

st.markdown("""
<div class="section-title">
Daftar Kriteria
</div>
""", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

cols = [col1, col2, col3]

for i, row in df_kriteria.iterrows():
    with cols[i % 3]:
        st.markdown(f"""
<div class="kriteria-card">
<div class="kriteria-kode">{row['Kode']}</div>
<div class="kriteria-nama">{row['Kriteria']}</div>
<div class="kriteria-bobot">{row['Bobot'] * 100:.0f}%</div>
</div>
""", unsafe_allow_html=True)


# ==================================================
# TABEL BOBOT
# ==================================================

st.divider()

st.markdown("""
<div class="section-title">
Tabel Bobot Kriteria
</div>
""", unsafe_allow_html=True)

tampilan = df_kriteria.copy()

tampilan["Bobot"] = tampilan["Bobot"].map(
    lambda x: f"{x:.0%}"
)

st.dataframe(
    tampilan,
    use_container_width=True,
    hide_index=True
)


# ==================================================
# TOTAL BOBOT
# ==================================================

st.markdown("<br>", unsafe_allow_html=True)

total_bobot = df_kriteria["Bobot"].sum()

st.markdown(f"""
<div class="total-card">
<div style="color:#698696; font-size:14px;">
Total Bobot Kriteria
</div>
<div style="color:#5289AD; font-size:30px; font-weight:700;">
{total_bobot:.0%}
</div>
<div style="color:#698696; font-size:13px;">
Jumlah keseluruhan bobot kriteria dalam metode SAW.
</div>
</div>
""", unsafe_allow_html=True)
