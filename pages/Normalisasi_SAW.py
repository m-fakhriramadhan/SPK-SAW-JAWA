import streamlit as st
import pandas as pd
from styles.load_style import load_global_style

st.set_page_config(
    page_title="Normalisasi SAW",
    page_icon="📈",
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
    margin-bottom: 12px;
}

.formula-title {
    color: #243C4C;
    font-size: 16px;
    font-weight: 700;
    margin-bottom: 8px;
}

.formula-description {
    color: #698696;
    font-size: 13px;
    line-height: 1.7;
}

.validation-card {
    background: #FFFFFF;
    border: 1px solid #DCE7E8;
    border-radius: 14px;
    padding: 20px;
    min-height: 110px;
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

kolom_kriteria = ["C1", "C2", "C3", "C4", "C5"]


# ==================================================
# VALIDASI DATA
# ==================================================

if df[kolom_kriteria].isna().any().any():
    st.error("Terdapat nilai kosong. Periksa dataset terlebih dahulu.")
    st.stop()


# ==================================================
# NORMALISASI
# ==================================================

hasil = df[["Kode", "Alternatif", "Provinsi"]].copy()

# C1, C3, C4, C5 menggunakan nilai / maksimum
for kolom in ["C1", "C3", "C4", "C5"]:
    nilai_maksimum = df[kolom].max()

    if nilai_maksimum == 0:
        st.error(f"Nilai maksimum {kolom} adalah nol.")
        st.stop()

    hasil[kolom] = df[kolom] / nilai_maksimum

# C2 menggunakan Min-Max
nilai_minimum_c2 = df["C2"].min()
nilai_maksimum_c2 = df["C2"].max()

if nilai_maksimum_c2 == nilai_minimum_c2:
    st.error("Nilai minimum dan maksimum C2 sama.")
    st.stop()

hasil["C2"] = (
    (df["C2"] - nilai_minimum_c2) /
    (nilai_maksimum_c2 - nilai_minimum_c2)
)


# ==================================================
# HEADER
# ==================================================

st.markdown("""
<div class="page-title">
📈 Normalisasi SAW
</div>
<div class="page-subtitle">
Proses normalisasi matriks keputusan berdasarkan
rumus yang digunakan dalam penelitian.
</div>
""", unsafe_allow_html=True)

st.divider()


# ==================================================
# INFORMASI
# ==================================================

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(f"""
<div class="info-card">
<div class="info-label">Jumlah Alternatif</div>
<div class="info-value">{len(df)}</div>
</div>
""", unsafe_allow_html=True)

with col2:
    st.markdown(f"""
<div class="info-card">
<div class="info-label">Jumlah Kriteria</div>
<div class="info-value">5</div>
</div>
""", unsafe_allow_html=True)

with col3:
    st.markdown("""
<div class="info-card">
<div class="info-label">Metode Normalisasi</div>
<div class="info-value">SAW</div>
</div>
""", unsafe_allow_html=True)


# ==================================================
# RUMUS NORMALISASI
# ==================================================

st.divider()

st.markdown("""
<div class="section-title">
Rumus Normalisasi
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="formula-card">
<div class="formula-title">
C1, C3, C4, dan C5
</div>
<div class="formula-description">
Normalisasi menggunakan pembagian nilai alternatif
dengan nilai maksimum pada masing-masing kriteria.
</div>
</div>
""", unsafe_allow_html=True)

st.latex(r"r_{ij} = \frac{x_{ij}}{\max_i(x_{ij})}")

st.markdown("""
<div class="formula-card">
<div class="formula-title">
C2 - Normalisasi Min-Max
</div>
<div class="formula-description">
Normalisasi menggunakan selisih nilai alternatif
dengan nilai minimum, dibagi rentang nilai maksimum
dan minimum pada kriteria C2.
</div>
</div>
""", unsafe_allow_html=True)

st.latex(
    r"r_{i2} = "
    r"\frac{x_{i2}-\min_i(x_{i2})}"
    r"{\max_i(x_{i2})-\min_i(x_{i2})}"
)


# ==================================================
# TABEL HASIL NORMALISASI
# ==================================================

st.divider()

st.markdown("""
<div class="section-title">
Tabel Matriks Normalisasi (R)
</div>
""", unsafe_allow_html=True)

st.dataframe(
    hasil,
    use_container_width=True,
    hide_index=True,
    height=500,
    column_config={
        "C1": st.column_config.NumberColumn(format="%.6f"),
        "C2": st.column_config.NumberColumn(format="%.6f"),
        "C3": st.column_config.NumberColumn(format="%.6f"),
        "C4": st.column_config.NumberColumn(format="%.6f"),
        "C5": st.column_config.NumberColumn(format="%.6f")
    }
)

st.caption(
    f"Berhasil menghitung normalisasi untuk {len(hasil)} alternatif."
)


# ==================================================
# VALIDASI HASIL NORMALISASI
# ==================================================

st.divider()

st.markdown("""
<div class="section-title">
Validasi Hasil Normalisasi
</div>
""", unsafe_allow_html=True)

nilai_normalisasi = hasil[kolom_kriteria]

nilai_minimum = nilai_normalisasi.min().min()
nilai_maksimum = nilai_normalisasi.max().max()

col1, col2 = st.columns(2)

with col1:
    st.markdown(f"""
<div class="validation-card">
<div class="info-label">Nilai Normalisasi Minimum</div>
<div class="info-value">{nilai_minimum:.6f}</div>
</div>
""", unsafe_allow_html=True)

with col2:
    st.markdown(f"""
<div class="validation-card">
<div class="info-label">Nilai Normalisasi Maksimum</div>
<div class="info-value">{nilai_maksimum:.6f}</div>
</div>
""", unsafe_allow_html=True)

if (
    (nilai_normalisasi >= 0).all().all()
    and (nilai_normalisasi <= 1).all().all()
):
    st.success("Semua nilai normalisasi berada dalam rentang 0–1.")
else:
    st.error("Ditemukan nilai normalisasi di luar rentang 0–1.")
