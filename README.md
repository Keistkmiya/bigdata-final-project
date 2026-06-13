# Big Data Final Project

## Judul Project
Implementasi Pipeline Big Data ETL dan ELT untuk Analisis Kendaraan Listrik dan Infrastruktur Charging Station di Washington State

## Deskripsi Singkat
Project ini membangun pipeline Big Data menggunakan dua pendekatan, yaitu **ETL** dan **ELT**, untuk mengolah data kendaraan listrik dan data charging station di Washington State. Project menghasilkan data warehouse berbasis SQLite, query SQL analitik, serta dataset siap pakai untuk dashboard analitik Power BI.

## Topik
Analitik Energi dan Lingkungan - Kendaraan Listrik dan Infrastruktur Charging Station

## Sumber Dataset

### Dataset 1
- Nama: Washington Electric Vehicle Population
- Format: CSV
- Link: https://data.wa.gov/api/views/f6w7-q2d2/rows.csv?accessType=DOWNLOAD
- Deskripsi: Dataset ini berisi populasi kendaraan listrik di Washington State, termasuk county, city, model year, make, model, electric range, dan atribut kendaraan lainnya.

### Dataset 2
- Nama: NREL Alternative Fuel Stations
- Format: API JSON
- Link: https://developer.nrel.gov/api/alt-fuel-stations/v1.json?api_key=YOUR_API_KEY&fuel_type=ELEC&state=WA
- Deskripsi: Dataset ini berisi data stasiun pengisian kendaraan listrik, termasuk lokasi, jenis akses, jaringan charging, dan jumlah charger.
- Catatan: Karena jumlah data asli kurang dari 100.000 baris, dilakukan synthetic data generation agar memenuhi requirement tugas.

## Struktur Repository

- `etl_pipeline/` : log ETL, validation log, transform log, load log
- `elt_pipeline/` : log ELT, metadata, validation log
- `raw/` : data mentah CSV dan JSON
- `datalake/` : data hasil augmentation dan hasil transformasi final
- `warehouse/` : SQLite warehouse dan hasil query SQL
- `dashboard/` : dataset dashboard, desain dashboard, README dashboard, screenshot dashboard
- `architecture_diagram.pdf` : diagram arsitektur sistem
- `architecture_diagram.png` : diagram arsitektur sistem versi PNG
- `report.pdf` : laporan akhir project
- `report.md` : versi markdown laporan akhir

## Pipeline yang Dibuat

### 1. ETL Pipeline
Tahapan ETL:
- Extract dari CSV dan API JSON
- Data cleaning
- Missing value handling
- Outlier handling dengan IQR
- Normalisasi dan encoding
- Data enrichment dan feature engineering
- Validasi kualitas data
- Load ke SQLite warehouse dengan star schema

### 2. ELT Pipeline
Tahapan ELT:
- Load raw data langsung ke SQLite warehouse
- Transformasi di dalam warehouse menggunakan SQL
- Cleaning, agregasi, join, feature engineering
- Validasi kualitas data
- Query analitik ELT

## Data Warehouse
Database menggunakan **SQLite** dengan skema utama ETL berbentuk **star schema**:
- `fact_ev_population`
- `dim_location`
- `dim_vehicle`
- `dim_time`
- `dim_charging_infrastructure`

## Dashboard
Dashboard disiapkan untuk Power BI menggunakan dataset hasil export view warehouse.
File dashboard berada di folder:
- `dashboard/dashboard_datasets/`

Visual utama dashboard:
- KPI Cards
- EV Trend by Model Year
- EV Type Distribution
- Top Vehicle Make
- Top City by EV Population
- Charging Infrastructure Level
- Charging Gap by ZIP Code
- BEV Ratio by County

## Script Pengambilan Data
Script pengambilan data terdapat pada notebook Google Colab ETL/ELT:
- Extract Source 1 dari link CSV
- Extract Source 2 dari API JSON

Jika diperlukan, script extract dapat dilihat pada bagian fungsi:
- `extract_etl_source1()`
- `extract_etl_source2()`

## File Penting untuk Pengumpulan
- Notebook Google Colab ETL dan ELT (sudah di-run)
- `architecture_diagram.png`
- `architecture_diagram.pdf`
- `report.pdf`
- dokumentasi data warehouse
- dashboard dan screenshot dashboard
- `README.md`

## Cara Menjalankan Ulang Project
1. Buka notebook Google Colab.
2. Buat struktur folder project.
3. Jalankan proses Extract Source 1 dan Source 2.
4. Jalankan augmentation untuk Source 2 jika diperlukan.
5. Jalankan seluruh pipeline ETL.
6. Jalankan seluruh pipeline ELT.
7. Jalankan persiapan dashboard.
8. Gunakan file hasil dashboard untuk Power BI.

## Catatan
- File credential dan API key tidak disertakan.
- Dataset besar tidak wajib diupload seluruhnya ke GitHub jika melebihi batas, cukup gunakan link atau penyimpanan eksternal jika diperlukan.
