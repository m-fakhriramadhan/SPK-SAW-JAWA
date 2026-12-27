import json
import pandas as pd

# MEMBACA EXCEL
df = pd.read_excel(
    "data/dataset_pdrb_jawa.xlsx",
    header=2,
    skiprows=[3]
)

# MEMBACA GEOJSON
with open(
    "data/indonesia_districts.geojson",
    encoding="utf-8"
) as file:
    geojson = json.load(file)

# PENYESUAIAN NAMA PROVINSI
mapping_provinsi = {
    "DI Yogyakarta": "Daerah Istimewa Yogyakarta",
    "DKI Jakarta": "Daerah Khusus Ibukota Jakarta"
}

# MEMBUAT DAFTAR WILAYAH GEOJSON
wilayah_geojson = set()

for feature in geojson["features"]:
    prop = feature["properties"]

    wilayah_geojson.add((
        prop["WADMKK"],
        prop["WADMPR"]
    ))

# PENYESUAIAN NAMA KABUPATEN/KOTA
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

# PROSES PENCOCOKAN
cocok = []
tidak_cocok = []

for _, row in df.iterrows():

    nama_excel = str(row["Kabupaten/Kota"]).strip()
    prov_excel = str(row["Provinsi"]).strip()

    nama_geojson = mapping_wilayah.get(
        nama_excel,
        nama_excel
    )

    # Kabupaten: hapus awalan Kabupaten
    if nama_geojson.startswith("Kabupaten "):
        nama_geojson = nama_geojson.replace(
            "Kabupaten ", "", 1
        )

    # Kota: pertahankan awalan Kota
    prov_geojson = mapping_provinsi.get(
        prov_excel,
        prov_excel
    )

    pasangan = (nama_geojson, prov_geojson)

    if pasangan in wilayah_geojson:
        cocok.append(pasangan)
    else:
        tidak_cocok.append(pasangan)

# HASIL VALIDASI
print("TOTAL ALTERNATIF:", len(df))
print("WILAYAH COCOK:", len(cocok))
print("WILAYAH TIDAK COCOK:", len(tidak_cocok))

print("\nDAFTAR WILAYAH TIDAK COCOK:")

for wilayah in tidak_cocok:
    print(wilayah)
