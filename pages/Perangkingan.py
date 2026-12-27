import streamlit as st
import pandas as pd
import plotly.express as px
import io
from styles.load_style import load_global_style

st.set_page_config(
    page_title="Perangkingan SAW",
    page_icon="🏆",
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

.rank-card {
    background: #FFFFFF;
    border: 1px solid #DCE7E8;
    border-top: 4px solid #5289AD;
    border-radius: 15px;
    padding: 22px;
    min-height: 155px;
    box-shadow: 0 3px 10px rgba(36, 60, 76, 0.04);
}

.rank-label {
    color: #698696;
    font-size: 14px;
    font-weight: 600;
}

.rank-value {
    color: #5289AD;
    font-size: 27px;
    font-weight: 700;
    margin-top: 8px;
    margin-bottom: 8px;
}

.rank-name {
    color: #243C4C;
    font-size: 16px;
    font-weight: 700;
    line-height: 1.5;
}

.rank-province {
    color: #698696;
    font-size: 13px;
    margin-top: 4px;
}

.info-card {
    background: #FFFFFF;
    border: 1px solid #DCE7E8;
    border-radius: 14px;
    padding: 18px;
    min-height: 100px;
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
hasil["Vi"] = Y[kolom].sum(axis=1)


# ==================================================
# PERANGKINGAN
# ==================================================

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
🏆 Perangkingan SAW
</div>
<div class="page-subtitle">
Hasil akhir pemeringkatan kabupaten/kota
berdasarkan nilai preferensi metode SAW.
</div>
""", unsafe_allow_html=True)

st.divider()


# ==================================================
# TIGA PERINGKAT TERATAS
# ==================================================

st.markdown("""
<div class="section-title">
🏅 Tiga Peringkat Teratas
</div>
""", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

for container, (_, row) in zip(
    [col1, col2, col3],
    hasil.head(3).iterrows()
):
    with container:
        st.markdown(f"""
<div class="rank-card">
<div class="rank-label">
Peringkat {row['Peringkat']}
</div>
<div class="rank-value">
{row['Vi']:.6f}
</div>
<div class="rank-name">
{row['Alternatif']}
</div>
<div class="rank-province">
{row['Provinsi']}
</div>
</div>
""", unsafe_allow_html=True)


# ==================================================
# RINGKASAN
# ==================================================

st.divider()

col1, col2 = st.columns(2)

with col1:
    st.markdown(f"""
<div class="info-card">
<div class="info-label">Total Alternatif</div>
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


# ==================================================
# FILTER PERANGKINGAN
# ==================================================

st.divider()

st.markdown("""
<div class="section-title">
Daftar Hasil Perangkingan
</div>
""", unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    pencarian = st.text_input(
        "Cari Kabupaten/Kota",
        placeholder="Masukkan nama wilayah..."
    )

with col2:
    provinsi = st.selectbox(
        "Filter Provinsi",
        ["Semua Provinsi"] + sorted(
            hasil["Provinsi"].dropna().unique().tolist()
        )
    )

tampilan = hasil.copy()

if pencarian:
    tampilan = tampilan[
        tampilan["Alternatif"].str.contains(
            pencarian,
            case=False,
            na=False
        )
    ]

if provinsi != "Semua Provinsi":
    tampilan = tampilan[
        tampilan["Provinsi"] == provinsi
    ]

st.caption(
    f"Menampilkan {len(tampilan)} dari {len(hasil)} alternatif."
)

st.dataframe(
    tampilan,
    use_container_width=True,
    hide_index=True,
    height=500,
    column_config={
        "Vi": st.column_config.NumberColumn(format="%.6f")
    }
)


# ==================================================
# GRAFIK TOP 10
# ==================================================

st.divider()

st.markdown("""
<div class="section-title">
Grafik 10 Peringkat Teratas
</div>
""", unsafe_allow_html=True)

top10 = hasil.head(10).sort_values(
    "Vi",
    ascending=True
)

fig = px.bar(
    top10,
    x="Vi",
    y="Alternatif",
    orientation="h",
    text="Vi",
    color="Vi",
    color_continuous_scale=["#ACBCBF", "#5289AD"],
    title="Top 10 Kabupaten/Kota Berdasarkan Nilai Vi"
)

fig.update_traces(
    texttemplate="%{text:.4f}",
    textposition="outside",
    cliponaxis=False
)

fig.update_layout(
    plot_bgcolor="#FFFFFF",
    paper_bgcolor="#FFFFFF",
    font_color="#243C4C",
    coloraxis_showscale=False,
    yaxis_title="Kabupaten/Kota",
    xaxis_title="Nilai Preferensi (Vi)",
    margin=dict(l=20, r=70, t=60, b=40)
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# ==================================================
# GRAFIK RATA-RATA VI PER PROVINSI
# ==================================================

st.divider()

st.markdown("""
<div class="section-title">
Perbandingan Nilai Preferensi Berdasarkan Provinsi
</div>
""", unsafe_allow_html=True)

rata_provinsi = (
    hasil.groupby("Provinsi")["Vi"]
    .mean()
    .reset_index()
    .sort_values("Vi", ascending=False)
)

fig_provinsi = px.bar(
    rata_provinsi,
    x="Provinsi",
    y="Vi",
    text="Vi",
    title="Rata-rata Nilai Preferensi (Vi) per Provinsi",
    color="Vi",
    color_continuous_scale=["#ACBCBF", "#5289AD"]
)

fig_provinsi.update_traces(
    texttemplate="%{text:.4f}",
    textposition="outside",
    cliponaxis=False
)

fig_provinsi.update_layout(
    xaxis_title="Provinsi",
    yaxis_title="Rata-rata Nilai Preferensi (Vi)",
    coloraxis_showscale=False,
    plot_bgcolor="#FFFFFF",
    paper_bgcolor="#FFFFFF",
    font_color="#243C4C",
    margin=dict(l=20, r=50, t=60, b=40)
)

st.plotly_chart(
    fig_provinsi,
    use_container_width=True
)


# ==================================================
# DOWNLOAD HASIL
# ==================================================

st.divider()

st.markdown("""
<div class="section-title">
Unduh Hasil Perangkingan
</div>
""", unsafe_allow_html=True)

col1, col2 = st.columns(2)

# Download CSV
file_csv = hasil.to_csv(
    index=False
).encode("utf-8-sig")

with col1:
    st.download_button(
        label="📥 Unduh Hasil (CSV)",
        data=file_csv,
        file_name="hasil_perangkingan_saw.csv",
        mime="text/csv",
        use_container_width=True
    )


# Download Excel
output = io.BytesIO()

with pd.ExcelWriter(output, engine="openpyxl") as writer:
    hasil.to_excel(
        writer,
        index=False,
        sheet_name="Hasil Perangkingan"
    )

file_excel = output.getvalue()

with col2:
    st.download_button(
        label="📊 Unduh Hasil (Excel)",
        data=file_excel,
        file_name="hasil_perangkingan_saw.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        use_container_width=True
    )
