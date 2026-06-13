# Laporan Tugas Besar Big Data

## Implementasi Pipeline Big Data ETL dan ELT serta Dashboard Analitik

## 1. Topik dan Studi Kasus

Topik yang dipilih pada project ini adalah **Analitik Energi dan Lingkungan**, dengan studi kasus analisis kendaraan listrik dan infrastruktur charging station di Washington State. Project ini bertujuan untuk membangun pipeline Big Data berbasis ETL dan ELT menggunakan dua sumber data berbeda, yaitu dataset populasi kendaraan listrik dan data stasiun pengisian kendaraan listrik.

Analisis ini digunakan untuk memahami distribusi kendaraan listrik, tren pertumbuhan berdasarkan tahun model, dominasi merek kendaraan, persebaran wilayah, serta hubungan antara jumlah kendaraan listrik dan ketersediaan infrastruktur charging.

## 2. Sumber Data

Project ini menggunakan dua sumber data:

1. **Washington Electric Vehicle Population - CSV**
   - Format: CSV
   - Jumlah baris mentah: 285.822
   - Jumlah kolom mentah: 16
   - File raw: `raw/ev_population_raw.csv`

2. **NREL/NLR Alternative Fuel Stations - API JSON**
   - Format: API JSON
   - Jumlah baris mentah: 3.350
   - Jumlah kolom mentah: 79
   - File raw: `raw/nrel_ev_stations_raw.json`

Karena sumber data kedua memiliki jumlah baris kurang dari 100.000, dilakukan **synthetic data generation** menggunakan metode **bootstrap sampling with replacement**. Data synthetic dibuat berdasarkan pola data asli dengan penambahan noise kecil pada kolom latitude, longitude, dan jumlah charger. Hasil akhir Source 2 setelah augmentation adalah 100.000 baris dan 82 kolom.

## 3. Arsitektur Sistem

Arsitektur sistem terdiri dari:

- Sumber data CSV dan API JSON
- Raw storage
- Pipeline ETL
- Pipeline ELT
- Data lake
- Data warehouse SQLite
- Dashboard analitik

Diagram arsitektur disimpan pada file:

`architecture_diagram.pdf`

## 4. Pipeline ETL

Pipeline ETL terdiri dari tiga tahap utama: Extract, Transform, dan Load.

### 4.1 Extract

Tahap Extract mengambil data dari dua sumber tanpa melakukan cleaning atau transformasi.

Fungsi yang digunakan:

- `extract_etl_source1()`
- `extract_etl_source2()`

Hasil extract:

| Source | Rows | Columns | Output |
|---|---:|---:|---|
| EV Population CSV | 285.822 | 16 | `raw/ev_population_raw.csv` |
| NREL/NLR API JSON | 3.350 | 74 | `raw/nrel_ev_stations_raw.json` |

Log extract disimpan pada:

- `etl_pipeline/etl_extract_log.csv`
- `etl_pipeline/etl_extract_log.json`

### 4.2 Data Augmentation Source 2

Source 2 memiliki baris kurang dari 100.000, sehingga dilakukan synthetic data generation.

Metode yang digunakan:

- Bootstrap sampling with replacement
- Noise kecil pada latitude dan longitude
- Variasi kecil pada jumlah charger

Hasil augmentation:

| Keterangan | Nilai |
|---|---:|
| Baris asli Source 2 | 3.350 |
| Baris synthetic dibuat | 96.650 |
| Baris akhir Source 2 | 100.000 |
| Kolom akhir Source 2 | 82 |

Keterbatasan metode ini adalah data synthetic tidak merepresentasikan stasiun baru yang benar-benar ada di dunia nyata, tetapi hanya simulasi berdasarkan pola data asli.

### 4.3 Transform

Tahap Transform dilakukan sebelum data masuk ke warehouse. Proses yang dilakukan:

- Standardisasi nama kolom menjadi lowercase dan snake_case
- Data cleaning Source 1 dan Source 2
- Menghapus duplicate berdasarkan primary key
- Menangani missing value
- Menstandarkan tipe data
- Menstandarkan format tanggal
- Outlier handling menggunakan metode IQR
- Normalisasi kolom numerik menggunakan Min-Max Scaling
- Encoding kolom kategorikal
- Data enrichment berdasarkan ZIP code
- Feature engineering
- Validasi kualitas data

Primary key yang digunakan:

- Source 1: `dol_vehicle_id`
- Source 2: `synthetic_record_id`

Hasil akhir transformasi:

| Dataset | Rows | Columns |
|---|---:|---:|
| Final EV Enriched Dataset | 285.822 | 49 |
| Final Station Dataset | 100.000 | 56 |
| Final Station ZIP Features | 356 | 13 |

Fitur baru yang dibuat antara lain:

- `vehicle_age`
- `range_category`
- `is_bev`
- `is_phev`
- `brand_model`
- `station_count`
- `total_chargers`
- `has_dc_fast_charger`
- `charging_infrastructure_level`
- `vehicles_per_station`
- `vehicles_per_charger`
- `bev_ratio_by_zip`

### 4.4 Validasi Kualitas Data ETL

Validasi kualitas data ETL menggunakan 9 aturan validasi:

1. Uniqueness check
2. Null check
3. Range check electric range
4. Range check model year
5. Datatype consistency
6. Referential integrity
7. Distribution check electric vehicle type
8. Distribution check top make ratio
9. Minimum row check

Hasil validasi:

| Total Rules | Passed | Failed |
|---:|---:|---:|
| 9 | 9 | 0 |

File validasi:

- `etl_pipeline/data_quality_validation_log.csv`
- `etl_pipeline/data_quality_validation_log.json`

### 4.5 Load

Tahap Load memuat data hasil transformasi ke data warehouse SQLite.

Database:

`warehouse/ev_bigdata_warehouse.db`

Skema yang digunakan adalah **star schema**, terdiri dari:

- `fact_ev_population`
- `dim_location`
- `dim_vehicle`
- `dim_time`
- `dim_charging_infrastructure`

Jumlah baris tabel warehouse:

| Table | Rows |
|---|---:|
| fact_ev_population | 285.822 |
| dim_location | 4.509 |
| dim_vehicle | 243 |
| dim_time | 12 |
| dim_charging_infrastructure | 1.159 |

Pipeline ETL juga menjalankan 10 query SQL analitik untuk eksplorasi dan verifikasi data.

## 5. Pipeline ELT

Pipeline ELT menggunakan sumber data yang sama, tetapi pendekatannya berbeda. Pada ELT, data raw dimuat terlebih dahulu ke warehouse, kemudian transformasi dilakukan setelah data berada di warehouse.

### 5.1 Extract dan Load

Raw table yang dibuat:

- `raw_elt_ev_population`
- `raw_elt_nrel_stations_augmented`

Hasil load raw table:

| Raw Table | Rows |
|---|---:|
| raw_elt_ev_population | 285.822 |
| raw_elt_nrel_stations_augmented | 100.000 |

Metadata ELT disimpan pada:

`elt_pipeline/elt_extract_load_metadata.json`

### 5.2 Transform

Transformasi ELT dilakukan menggunakan SQL di dalam SQLite. Proses yang dilakukan:

- Cleaning raw table
- Standardisasi kolom penting
- Deduplikasi
- Range handling
- Agregasi stasiun berdasarkan ZIP code
- Agregasi kendaraan berdasarkan ZIP code
- Join antara data kendaraan dan data stasiun
- Feature engineering berbasis SQL
- Validasi kualitas data

Tabel hasil ELT:

- `elt_ev_clean_base`
- `elt_station_clean_base`
- `elt_station_zip_features`
- `elt_vehicle_zip_features`
- `elt_ev_enriched_analytics`

Hasil akhir ELT:

| Dataset | Rows | Columns |
|---|---:|---:|
| final_elt_ev_enriched_analytics | 285.822 | 39 |

### 5.3 Validasi Kualitas Data ELT

Validasi ELT menggunakan 9 aturan validasi. Hasil validasi:

| Total Rules | Passed | Failed |
|---:|---:|---:|
| 9 | 9 | 0 |

File validasi ELT:

- `elt_pipeline/elt_data_quality_validation_log.csv`
- `elt_pipeline/elt_data_quality_validation_log.json`

Pipeline ELT juga menjalankan 10 query SQL analitik.

## 6. Dashboard Analitik

Dashboard disiapkan menggunakan data dari warehouse SQLite dan hasil export view analitik.

Tool dashboard yang direkomendasikan:

**Power BI**

Dashboard dataset berada pada:

`dashboard/dashboard_datasets`

View dashboard yang dibuat:

1. `vw_dashboard_kpi`
2. `vw_dashboard_ev_trend_by_year`
3. `vw_dashboard_ev_type_distribution`
4. `vw_dashboard_top_make`
5. `vw_dashboard_top_city`
6. `vw_dashboard_charging_infrastructure`
7. `vw_dashboard_zip_charging_gap`
8. `vw_dashboard_county_bev_ratio`

KPI yang disiapkan:

- Total EV Records
- Unique EV Count
- Total Cities
- Total Counties
- Average Electric Range
- Average Vehicles per Charger

Visualisasi yang dirancang:

- EV Trend by Model Year
- EV Type Distribution
- Top Vehicle Make
- Top City by EV Population
- Charging Infrastructure Level
- Charging Gap by ZIP Code
- BEV Ratio by County

Filter interaktif:

- model_year
- county
- city
- make
- electric_vehicle_type
- charging_infrastructure_level

## 7. Perbandingan ETL dan ELT

ETL melakukan transformasi sebelum data masuk ke warehouse. Pendekatan ini cocok untuk proses cleaning dan feature engineering yang kompleks menggunakan Python. ETL memudahkan kontrol kualitas data secara detail sebelum data dimuat ke warehouse.

ELT memuat data raw terlebih dahulu ke warehouse, kemudian transformasi dilakukan di dalam warehouse menggunakan SQL. Pendekatan ini cocok untuk menjaga data mentah tetap tersedia, mendukung audit data, dan menjalankan transformasi berbasis query secara langsung.

Perbandingan hasil:

| Aspek | ETL | ELT |
|---|---|---|
| Waktu transformasi | Sebelum load | Setelah load |
| Lokasi transformasi | Python / Pandas | SQLite / SQL |
| Data raw di warehouse | Tidak utama | Ya |
| Output final | Star schema | Analytics table |
| Validasi | 9 lolos, 0 gagal | 9 lolos, 0 gagal |
| Query analitik | 10 query | 10 query |

## 8. Kesimpulan

Project ini berhasil mengimplementasikan pipeline Big Data ETL dan ELT menggunakan dua sumber data berbeda, yaitu CSV dan API JSON. Dataset kedua yang awalnya kurang dari 100.000 baris berhasil memenuhi syarat melalui synthetic data generation. Pipeline ETL berhasil menghasilkan star schema pada SQLite data warehouse, sedangkan pipeline ELT berhasil menghasilkan tabel analitik melalui transformasi SQL di warehouse.

Hasil analisis menunjukkan bahwa populasi kendaraan listrik di Washington State didominasi oleh Battery Electric Vehicle, dengan Tesla sebagai merek terbesar. Beberapa wilayah memiliki rasio kendaraan terhadap charger yang tinggi, sehingga dapat menjadi indikator kebutuhan pengembangan infrastruktur charging. Dashboard analitik telah disiapkan untuk menampilkan KPI, tren waktu, distribusi kendaraan, perbandingan wilayah, serta charging gap berdasarkan ZIP code.

## 9. Daftar File Penting

- `architecture_diagram.pdf`
- `report.md`
- `warehouse/ev_bigdata_warehouse.db`
- `datalake/final_ev_enriched_dataset.csv`
- `datalake/final_elt_ev_enriched_analytics.csv`
- `etl_pipeline/etl_extract_log.csv`
- `etl_pipeline/etl_transform_log.csv`
- `etl_pipeline/etl_load_log.csv`
- `elt_pipeline/elt_pipeline_log.csv`
- `dashboard/README_DASHBOARD.md`
- `dashboard/dashboard_final_summary.json`
