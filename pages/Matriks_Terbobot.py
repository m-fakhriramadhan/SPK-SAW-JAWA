import streamlit as st
import pandas as pd
from styles.load_style import load_global_style

st.set_page_config(
    page_title="Matriks Terbobot",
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
    margin-top: 15px;
    margin-bottom: 12px;
}

.weight-card {
    background: #FFFFFF;
    border: 1px solid #DCE7E8;
    border-radius: 14px;
    padding: 18px;
    min-height: 105px;
    box-shadow: 0 3px 10px rgba(36, 60, 76, 0.04);
}

.weight-code {
    color: #698696;
    font-size: 14px;
    font-weight: 600;
}

.weight-value {
    color: #5289AD;
    font-size: 27px;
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

.validation-card {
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
# PERHITUNGAN MATRIKS TERBOBOT
# ==================================================

Y = R.copy()

for c in kolom:
    Y[c] = R[c] * bobot[c]

hasil = df[["Kode", "Alternatif", "Provinsi"]].copy()

for c in kolom:
    hasil[c] = Y[c]


# ==================================================
# HEADER
# ==================================================

st.markdown("""
<div class="page-title">
⚖️ Matriks Normalisasi Terbobot
</div>
<div class="page-subtitle">
Perhitungan nilai normalisasi yang dikalikan
dengan bobot masing-masing kriteria.
</div>
""", unsafe_allow_html=True)

st.divider()


# ==================================================
# BOBOT KRITERIA
# ==================================================

st.markdown("""
<div class="section-title">
Bobot Kriteria
</div>
""", unsafe_allow_html=True)

cols = st.columns(5)

for container, (kode, nilai) in zip(cols, bobot.items()):
    with container:
        st.markdown(f"""
<div class="weight-card">
<div class="weight-code">{kode}</div>
<div class="weight-value">{nilai:.0%}</div>
</div>
""", unsafe_allow_html=True)


# ==================================================
# RUMUS
# ==================================================

st.divider()

st.markdown("""
<div class="section-title">
Rumus Matriks Terbobot
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="formula-card">
<div style="color:#698696; font-size:14px;">
Setiap nilai normalisasi dikalikan dengan bobot
kriteria yang telah ditentukan.
</div>
</div>
""", unsafe_allow_html=True)

st.latex(r"y_{ij}=w_j \times r_{ij}")


# ==================================================
# TABEL MATRIKS TERBOBOT
# ==================================================

st.divider()

st.markdown("""
<div class="section-title">
Tabel Matriks Normalisasi Terbobot (Y)
</div>
""", unsafe_allow_html=True)

st.dataframe(
    hasil,
    use_container_width=True,
    hide_index=True,
    height=500,
    column_config={
        c: st.column_config.NumberColumn(format="%.6f")
        for c in kolom
    }
)

st.caption(
    f"Total data terbobot: {len(hasil)} alternatif."
)


# ==================================================
# VALIDASI
# ==================================================

st.divider()

st.markdown("""
<div class="section-title">
Validasi Matriks Terbobot
</div>
""", unsafe_allow_html=True)

total_bobot = sum(bobot.values())

st.markdown(f"""
<div class="validation-card">
<div style="color:#698696; font-size:14px;">
Total Bobot Kriteria
</div>
<div style="color:#5289AD; font-size:30px; font-weight:700;">
{total_bobot:.0%}
</div>
<div style="color:#698696; font-size:13px;">
Jumlah keseluruhan bobot yang digunakan dalam perhitungan.
</div>
</div>
""", unsafe_allow_html=True)

if abs(total_bobot - 1.0) < 1e-9:
    st.success(
        "Matriks terbobot berhasil dihitung menggunakan bobot penelitian."
    )
else:
    st.error("Total bobot tidak sama dengan 100%.")
