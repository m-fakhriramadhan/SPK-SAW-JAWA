import streamlit as st
import pandas as pd
import json
import plotly.express as px
from styles.load_style import load_global_style

st.set_page_config(
    page_title="Peta Persebaran SAW",
    page_icon="🗺️",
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

.map-info-card {
    background: #FFFFFF;
    border: 1px solid #DCE7E8;
    border-top: 4px solid #5289AD;
    border-radius: 13px;
    padding: 18px;
    min-height: 105px;
    box-shadow: 0 3px 12px rgba(36, 60, 76, 0.04);
}

.map-info-label {
    color: #698696;
    font-size: 13px;
    font-weight: 600;
    margin-bottom: 8px;
}

.map-info-value {
    color: #243C4C;
    font-size: 25px;
    font-weight: 750;
}

.map-note {
    background: #EAF1F2;
    border-left: 4px solid #5289AD;
    border-radius: 8px;
    padding: 13px 16px;
    color: #243C4C;
    font-size: 14px;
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

.stSelectbox label {
    color: #243C4C;
    font-weight: 600;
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


# ==================================================
# PERHITUNGAN SAW
# ==================================================

kolom = ["C1", "C2", "C3", "C4", "C5"]

if df[kolom].isna().any().any():
    st.error("Dataset mengandung nilai kosong.")
    st.stop()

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

bobot = {
    "C1": 0.25,
    "C2": 0.25,
    "C3": 0.20,
    "C4": 0.15,
    "C5": 0.15
}

Y = R.copy()

for c in kolom:
    Y[c] = R[c] * bobot[c]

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
# PEMETAAN NAMA WILAYAH
# ==================================================

mapping_provinsi = {
    "DI Yogyakarta": "Daerah Istimewa Yogyakarta",
    "DKI Jakarta": "Daerah Khusus Ibukota Jakarta"
}

mapping_wilayah = {
    "Kabupaten Kepulauan Seribu":
        "Administrasi Kepulauan Seribu",

    "Kota Jakarta Barat":
        "Kota Administrasi Jakarta Barat",

    "Kota Jakarta Pusat":
        "Kota Administrasi Jakarta Pusat",

    "Kota Jakarta Selatan":
        "Kota Administrasi Jakarta Selatan",

    "Kota Jakarta Timur":
        "Kota Administrasi Jakarta Timur",

    "Kota Jakarta Utara":
        "Kota Administrasi Jakarta Utara"
}

hasil["Nama_GeoJSON"] = hasil["Alternatif"].apply(
    lambda nama: mapping_wilayah.get(
        nama,
        nama.replace("Kabupaten ", "", 1)
        if nama.startswith("Kabupaten ")
        else nama
    )
)

hasil["Provinsi_GeoJSON"] = hasil["Provinsi"].map(
    lambda nama: mapping_provinsi.get(nama, nama)
)


# ==================================================
# MEMBACA GEOJSON
# ==================================================

@st.cache_data
def load_geojson():
    with open(
        "data/indonesia_districts.geojson",
        encoding="utf-8"
    ) as file:
        return json.load(file)


geojson = load_geojson()


# ==================================================
# FILTER 119 WILAYAH
# ==================================================

kode_wilayah = set(
    zip(
        hasil["Nama_GeoJSON"],
        hasil["Provinsi_GeoJSON"]
    )
)

geojson_jawa = {
    "type": "FeatureCollection",
    "features": [
        feature
        for feature in geojson["features"]
        if (
            feature["properties"]["WADMKK"],
            feature["properties"]["WADMPR"]
        ) in kode_wilayah
    ]
}


# ==================================================
# VALIDASI GEOJSON
# ==================================================

if len(geojson_jawa["features"]) != len(hasil):
    st.error(
        "Jumlah wilayah GeoJSON tidak sama dengan "
        "jumlah alternatif hasil SAW."
    )
    st.stop()


# ==================================================
# MENGGABUNGKAN NILAI SAW KE GEOJSON
# ==================================================

nilai_wilayah = {
    (row["Nama_GeoJSON"], row["Provinsi_GeoJSON"]): row
    for _, row in hasil.iterrows()
}

for feature in geojson_jawa["features"]:
    prop = feature["properties"]

    key = (
        prop["WADMKK"],
        prop["WADMPR"]
    )

    row = nilai_wilayah[key]

    prop["Alternatif"] = row["Alternatif"]
    prop["Provinsi"] = row["Provinsi"]
    prop["Kode"] = row["Kode"]
    prop["Peringkat"] = int(row["Peringkat"])
    prop["Vi"] = float(row["Vi"])


# ==================================================
# HEADER
# ==================================================

st.markdown("""
<div class="page-title">
🗺️ Peta Persebaran Hasil SAW
</div>
<div class="page-subtitle">
Visualisasi geografis nilai preferensi 119 kabupaten/kota
di Pulau Jawa berdasarkan metode Simple Additive Weighting.
</div>
""", unsafe_allow_html=True)

st.divider()


# ==================================================
# RINGKASAN
# ==================================================

st.markdown(
    '<div class="section-title">Ringkasan Persebaran</div>',
    unsafe_allow_html=True
)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(f"""
<div class="map-info-card">
<div class="map-info-label">TOTAL WILAYAH</div>
<div class="map-info-value">{len(hasil)}</div>
</div>
""", unsafe_allow_html=True)

with col2:
    st.markdown(f"""
<div class="map-info-card">
<div class="map-info-label">NILAI VI TERTINGGI</div>
<div class="map-info-value">{hasil['Vi'].max():.6f}</div>
</div>
""", unsafe_allow_html=True)

with col3:
    st.markdown(f"""
<div class="map-info-card">
<div class="map-info-label">NILAI VI TERENDAH</div>
<div class="map-info-value">{hasil['Vi'].min():.6f}</div>
</div>
""", unsafe_allow_html=True)


# ==================================================
# FILTER PROVINSI
# ==================================================

st.divider()

st.markdown(
    '<div class="section-title">Peta Persebaran Kabupaten/Kota</div>',
    unsafe_allow_html=True
)

st.caption(
    "Pilih provinsi untuk menampilkan wilayah tertentu. "
    "Pilih Semua Provinsi untuk melihat seluruh wilayah di Pulau Jawa."
)

pilihan_provinsi = st.selectbox(
    "Pilih Provinsi",
    ["Semua Provinsi"] + sorted(
        hasil["Provinsi"].unique().tolist()
    )
)

if pilihan_provinsi == "Semua Provinsi":
    hasil_filter = hasil.copy()
else:
    hasil_filter = hasil[
        hasil["Provinsi"] == pilihan_provinsi
    ]

nama_filter = set(
    zip(
        hasil_filter["Nama_GeoJSON"],
        hasil_filter["Provinsi_GeoJSON"]
    )
)

geojson_filter = {
    "type": "FeatureCollection",
    "features": [
        feature
        for feature in geojson_jawa["features"]
        if (
            feature["properties"]["WADMKK"],
            feature["properties"]["WADMPR"]
        ) in nama_filter
    ]
}


# ==================================================
# INFORMASI FILTER
# ==================================================

st.markdown(f"""
<div class="map-note">
<strong>Wilayah ditampilkan:</strong> {len(hasil_filter)} kabupaten/kota
&nbsp; | &nbsp;
<strong>Provinsi:</strong> {pilihan_provinsi}
</div>
""", unsafe_allow_html=True)


# ==================================================
# MEMBUAT PETA
# ==================================================

fig = px.choropleth_map(
    hasil_filter,
    geojson=geojson_filter,
    locations="Alternatif",
    featureidkey="properties.Alternatif",
    color="Vi",
    hover_name="Alternatif",
    hover_data={
        "Provinsi": True,
        "Peringkat": True,
        "Vi": ":.6f",
        "Alternatif": False
    },
    color_continuous_scale=[
        "#ACBCBF",
        "#698696",
        "#5289AD",
        "#243C4C"
    ],
    map_style="carto-positron",
    center={"lat": -7.2, "lon": 110.0},
    zoom=5,
    opacity=0.75
)

fig.update_layout(
    height=650,
    margin={"r": 0, "t": 20, "l": 0, "b": 0},
    paper_bgcolor="#F4FCFB",
    font_color="#243C4C",
    coloraxis_colorbar={
        "title": "Nilai Vi",
        "thickness": 16,
        "len": 0.75
    }
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# ==================================================
# KETERANGAN PETA
# ==================================================

st.caption(
    "Keterangan: Warna wilayah merepresentasikan nilai preferensi "
    "(Vi). Semakin gelap warna wilayah, semakin tinggi nilai Vi "
    "berdasarkan skala warna peta."
)


# ==================================================
# TABEL WILAYAH
# ==================================================

st.divider()

st.markdown(
    '<div class="section-title">Daftar Wilayah pada Peta</div>',
    unsafe_allow_html=True
)

st.caption(
    "Tabel berikut menampilkan peringkat dan nilai preferensi "
    "wilayah sesuai pilihan provinsi."
)

st.dataframe(
    hasil_filter[
        ["Peringkat", "Kode", "Alternatif", "Provinsi", "Vi"]
    ],
    use_container_width=True,
    hide_index=True,
    column_config={
        "Vi": st.column_config.NumberColumn(
            format="%.6f"
        )
    }
)
