import streamlit as st

st.set_page_config(
    page_title="Ekonomi Jawa",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==================================================
# CSS - ARCTIC REFLECTION
# ==================================================

st.markdown("""
<style>

/* ================================================
   WARNA DAN BACKGROUND
================================================ */

:root {
    --navy: #243C4C;
    --blue: #5289AD;
    --slate: #698696;
    --grey: #ACBCBF;
    --background: #F4FCFB;
    --white: #FFFFFF;
}

.stApp {
    background-color: #F4FCFB;
}

.block-container {
    max-width: 1350px;
    padding-top: 2rem;
    padding-bottom: 2.5rem;
}

/* ================================================
   TYPOGRAPHY
================================================ */

h1, h2, h3, h4 {
    color: #243C4C;
}

h1 {
    font-size: 2.25rem !important;
    font-weight: 700 !important;
}

h2 {
    font-size: 1.65rem !important;
    font-weight: 700 !important;
}

h3 {
    font-size: 1.25rem !important;
    font-weight: 650 !important;
}

p {
    color: #526775;
}

/* Jarak antarbagian */
div[data-testid="stVerticalBlock"] {
    gap: 1rem;
}

div[data-testid="stHorizontalBlock"] {
    gap: 1rem;
}

hr {
    margin: 1.3rem 0;
    border-color: #DCE7E8;
}

/* ================================================
   SIDEBAR
================================================ */

section[data-testid="stSidebar"] {
    background-color: #243C4C;
}

section[data-testid="stSidebar"] * {
    color: #F4FCFB;
}

section[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
    color: #D4E0E4;
}

/* Navigasi sidebar */
section[data-testid="stSidebar"] a {
    color: #F4FCFB !important;
}

section[data-testid="stSidebar"] a:hover {
    background-color: #36566A;
    border-radius: 8px;
}

/* ================================================
   HEADER DASHBOARD
================================================ */

.header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 12px;
    padding: 10px 0;
    overflow: visible;
}

.header-brand {
    display: flex;
    align-items: center;
    gap: 12px;
    min-height: 48px;
    overflow: visible;
}

.header-icon {
    font-size: 36px;
    line-height: 1;
}

.header-title {
    color: #243C4C;
    font-size: 2.25rem;
    font-weight: 700;
    line-height: 1.4;
    padding: 3px 0;
    overflow: visible;
}

.header-badge {
    background: #E3EFF3;
    color: #365F78;
    padding: 8px 15px;
    border-radius: 20px;
    font-size: 13px;
    font-weight: 700;
    border: 1px solid #C8DCE3;
}

.header-description {
    color: #698696;
    font-size: 15px;
    margin-top: 12px;
    line-height: 1.7;
}

/* ================================================
   KARTU STATISTIK
================================================ */

.dashboard-card {
    background: #FFFFFF;
    border: 1px solid #DCE7E8;
    border-radius: 15px;
    padding: 21px;
    min-height: 125px;
    box-shadow: 0 3px 10px rgba(36, 60, 76, 0.04);
    transition: all 0.2s ease;
}

.dashboard-card:hover {
    border-color: #ACBCBF;
    transform: translateY(-2px);
    box-shadow: 0 5px 15px rgba(36, 60, 76, 0.08);
}

.card-label {
    color: #698696;
    font-size: 14px;
}

.card-value {
    color: #5289AD;
    font-size: 30px;
    font-weight: 750;
    margin-top: 9px;
}

.card-description {
    color: #82979F;
    font-size: 12px;
    margin-top: 5px;
}

/* ================================================
   KARTU SAMBUTAN
================================================ */

.welcome-card {
    background: #FFFFFF;
    border: 1px solid #DCE7E8;
    border-radius: 16px;
    padding: 25px 28px;
    box-shadow: 0 3px 10px rgba(36, 60, 76, 0.04);
}

.welcome-title {
    color: #243C4C;
    font-size: 25px;
    font-weight: 750;
    margin-bottom: 10px;
}

.welcome-description {
    color: #698696;
    font-size: 15px;
    line-height: 1.8;
    margin: 0;
}

/* ================================================
   KARTU METODE
================================================ */

.method-card {
    background: #FFFFFF;
    border: 1px solid #DCE7E8;
    border-left: 5px solid #5289AD;
    border-radius: 14px;
    padding: 21px 23px;
}

.method-title {
    color: #5289AD;
    font-size: 19px;
    font-weight: 700;
    margin-bottom: 9px;
}

.method-description {
    color: #698696;
    font-size: 14px;
    line-height: 1.7;
    margin: 0;
}

/* ================================================
   KARTU KRITERIA
================================================ */

.criteria-card {
    background: #FFFFFF;
    border: 1px solid #DCE7E8;
    border-radius: 14px;
    padding: 18px;
    min-height: 155px;
    height: 100%;
    box-shadow: 0 2px 8px rgba(36, 60, 76, 0.03);
    transition: all 0.2s ease;
}

.criteria-card:hover {
    border-color: #ACBCBF;
    transform: translateY(-2px);
}

.criteria-code {
    color: #5289AD;
    font-size: 22px;
    font-weight: 750;
    margin-bottom: 12px;
}

.criteria-name {
    color: #698696;
    font-size: 13px;
    line-height: 1.6;
    min-height: 43px;
}

.criteria-weight {
    color: #243C4C;
    font-size: 13px;
    font-weight: 700;
    margin-top: 12px;
}

/* ================================================
   KARTU NAVIGASI
================================================ */

.navigation-card {
    background: #FFFFFF;
    border: 1px solid #DCE7E8;
    border-radius: 15px;
    padding: 20px;
    min-height: 145px;
    height: 100%;
    box-shadow: 0 3px 10px rgba(36, 60, 76, 0.04);
}

.navigation-title {
    color: #5289AD;
    font-size: 18px;
    font-weight: 700;
    margin-bottom: 10px;
}

.navigation-description {
    color: #698696;
    font-size: 13px;
    line-height: 1.7;
}

/* ================================================
   BUTTON
================================================ */

.stButton > button {
    background: #5289AD !important;
    color: #FFFFFF !important;
    border: 1px solid #5289AD !important;
    border-radius: 10px !important;
    min-height: 44px;
    font-size: 14px;
    font-weight: 700;
    box-shadow: 0 3px 8px rgba(82, 137, 173, 0.15);
    transition: all 0.2s ease;
}

.stButton > button p,
.stButton > button span,
.stButton > button div {
    color: #FFFFFF !important;
}

.stButton > button:hover {
    background: #698696 !important;
    color: #FFFFFF !important;
    border-color: #698696 !important;
    box-shadow: 0 4px 12px rgba(36, 60, 76, 0.16);
    transform: translateY(-1px);
}

/* ================================================
   FOOTER
================================================ */

.footer {
    text-align: center;
    padding: 18px 0 5px 0;
    color: #82979F;
    font-size: 12px;
    line-height: 1.8;
}

.footer strong {
    color: #243C4C;
}

/* ================================================
   RESPONSIVE
================================================ */

@media (max-width: 768px) {
    .header-title {
        font-size: 1.8rem;
    }

    .header-icon {
        font-size: 30px;
    }

    .welcome-card {
        padding: 20px;
    }

    .dashboard-card {
        padding: 16px;
    }
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# HEADER
# ==================================================

st.markdown("""
<div class="header">
<div class="header-brand">
    <span class="header-icon">📊</span>
    <span class="header-title">Ekonomi Jawa</span>
</div>

<span class="header-badge">
SPK • METODE SAW
</span>
</div>

<div class="header-description">
Sistem Pendukung Keputusan Pemeringkatan Kondisi Ekonomi
Kabupaten/Kota di Pulau Jawa
</div>
""", unsafe_allow_html=True)

st.divider()


# ==================================================
# RINGKASAN SISTEM
# ==================================================

st.subheader("Ringkasan Sistem")

statistik = [
    ("Jumlah Alternatif", "119", "Kabupaten/Kota"),
    ("Jumlah Provinsi", "6", "Pulau Jawa"),
    ("Jumlah Kriteria", "5", "Kriteria penilaian"),
    ("Metode SPK", "SAW", "Simple Additive Weighting")
]

cols = st.columns(4)

for col, (label, value, desc) in zip(cols, statistik):
    with col:
        st.markdown(f"""
        <div class="dashboard-card">
            <div class="card-label">{label}</div>
            <div class="card-value">{value}</div>
            <div class="card-description">{desc}</div>
        </div>
        """, unsafe_allow_html=True)


# ==================================================
# SAMBUTAN
# ==================================================

st.markdown("""
<div class="welcome-card">
<div class="welcome-title">
Selamat Datang di Ekonomi Jawa!
</div>
<div class="welcome-description">
Sistem Pendukung Keputusan untuk menganalisis dan
memeringkat kondisi ekonomi 119 kabupaten/kota di Pulau Jawa
berdasarkan data PDRB tahun 2024 menggunakan metode
<b>Simple Additive Weighting (SAW)</b>.
</div>
</div>
""", unsafe_allow_html=True)

# ==================================================
# METODE DAN KRITERIA
# ==================================================

st.markdown("<br>", unsafe_allow_html=True)

st.subheader("Metode dan Kriteria Penilaian")

st.markdown("""
<div class="method-card">
<div class="method-title">
Simple Additive Weighting (SAW)
</div>
<div class="method-description">
Metode SAW melakukan normalisasi matriks keputusan,
mengalikan nilai normalisasi dengan bobot kriteria,
kemudian menjumlahkan seluruh nilai terbobot
untuk memperoleh nilai preferensi setiap alternatif.
</div>
</div>
""", unsafe_allow_html=True)
st.markdown("<br>", unsafe_allow_html=True)


# ==================================================
# KRITERIA
# ==================================================

kriteria = [
    ("C1", "PDRB per Kapita ADHB", "25%"),
    ("C2", "Laju Pertumbuhan PDRB ADHK", "25%"),
    ("C3", "PDRB Industri Pengolahan ADHK", "20%"),
    ("C4", "PDRB Perdagangan Besar dan Eceran ADHK", "15%"),
    ("C5", "PDRB Pertanian, Kehutanan, dan Perikanan ADHK", "15%")
]

cols = st.columns(5)

for col, (kode, nama, bobot) in zip(cols, kriteria):
    with col:
        st.markdown(f"""
<div class="criteria-card">
<div class="criteria-code">{kode}</div>
<div class="criteria-name">{nama}</div>
<div class="criteria-weight">Bobot {bobot}</div>
</div>
""", unsafe_allow_html=True)
        
# ==================================================
# NAVIGASI HASIL ANALISIS
# ==================================================

st.markdown("<br>", unsafe_allow_html=True)

st.subheader("Jelajahi Hasil Analisis")

st.caption(
    "Pilih fitur berikut untuk melihat hasil pengolahan data."
)

navigasi = [
    (
        "🏆 Perangkingan",
        "Melihat urutan peringkat 119 kabupaten/kota berdasarkan nilai preferensi SAW.",
        "Lihat Perangkingan →",
        "pages/Perangkingan.py"
    ),
    (
        "📑 Analisis Hasil",
        "Melihat statistik, distribusi nilai, dan kontribusi setiap kriteria.",
        "Lihat Analisis →",
        "pages/Analisis_Hasil.py"
    ),
    (
        "🗺️ Peta Persebaran",
        "Melihat persebaran nilai preferensi kabupaten/kota secara geografis.",
        "Lihat Peta →",
        "pages/Peta_Persebaran.py"
    )
]

cols = st.columns(3)

for col, (judul, deskripsi, label, halaman) in zip(cols, navigasi):
    with col:
        st.markdown(f"""
<div class="navigation-card">
<div class="navigation-title">{judul}</div>
<div class="navigation-description">{deskripsi}</div>
</div>
""", unsafe_allow_html=True)

        if st.button(
            label,
            key=f"nav_{halaman}",
            use_container_width=True
        ):
            st.switch_page(halaman)
            
# ==================================================
# FOOTER
# ==================================================

st.divider()

st.markdown("""
<div class="footer">
    <strong>Ekonomi Jawa</strong><br>
    Sistem Pendukung Keputusan Pemeringkatan Kondisi Ekonomi<br>
    Sumber Data: Badan Pusat Statistik (BPS) • PDRB Tahun 2024<br>
    Metode: Simple Additive Weighting (SAW)
</div>
""", unsafe_allow_html=True)
