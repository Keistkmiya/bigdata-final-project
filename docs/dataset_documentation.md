# Dokumentasi Dataset

## Ringkasan
Project ini menggunakan dua sumber data utama untuk analisis kendaraan listrik dan infrastruktur charging station di Washington State.

## Source Dataset 1

### Nama Dataset
Washington Electric Vehicle Population Data

### Format
CSV

### Original Link
https://data.wa.gov/api/views/f6w7-q2d2/rows.csv?accessType=DOWNLOAD

### Jumlah Data
- Jumlah baris asli: 285,822
- Jumlah kolom asli: 16

### Deskripsi
Dataset ini berisi data populasi kendaraan listrik di Washington State. Data mencakup informasi lokasi kendaraan, tahun model, merek kendaraan, model kendaraan, tipe kendaraan listrik, electric range, dan atribut administratif lainnya.

### Peran dalam Project
Dataset ini digunakan sebagai data utama untuk menganalisis persebaran kendaraan listrik berdasarkan lokasi, tahun, merek, tipe kendaraan, dan karakteristik kendaraan.

## Source Dataset 2

### Nama Dataset
NREL Alternative Fuel Stations - Electric Vehicle Charging Stations

### Format
API JSON

### Original Link
https://developer.nrel.gov/api/alt-fuel-stations/v1.json

### Parameter API
```text
fuel_type=ELEC
state=WA
limit=all
```

### Jumlah Data
- Jumlah baris asli dari API: 3,350
- Jumlah baris setelah augmentation: 100,000
- Jumlah kolom setelah augmentation: 82

### Deskripsi
Dataset ini berisi informasi stasiun pengisian kendaraan listrik, termasuk lokasi, alamat, kota, ZIP code, jaringan charging, jenis akses, dan jumlah charger.

### Peran dalam Project
Dataset ini digunakan untuk mengukur ketersediaan infrastruktur charging station dan menghubungkannya dengan data populasi kendaraan listrik berdasarkan ZIP code.

## Metode Augmentation Source Dataset 2

Karena jumlah data asli Source Dataset 2 belum mencapai 100,000 baris, dilakukan synthetic data generation.

Metode yang digunakan:
- Bootstrap sampling dengan replacement dari data asli
- Penambahan kolom penanda `is_synthetic`
- Penambahan `source_station_id` untuk melacak data asal
- Penambahan `synthetic_record_id` sebagai primary key unik
- Penambahan sedikit variasi pada latitude, longitude, dan jumlah charger

Tujuan augmentation adalah memenuhi requirement minimal 100,000 baris tanpa menghilangkan pola umum dari data asli.

## Hubungan Antar Dataset

Kedua dataset digabungkan menggunakan atribut lokasi berbasis ZIP code:

```text
Source Dataset 1: postal_code
Source Dataset 2: zip
```

Hasil join digunakan untuk membentuk fitur analitik seperti:
- jumlah charging station per ZIP code
- total charger per ZIP code
- vehicles per station
- vehicles per charger
- charging infrastructure level
- BEV ratio by ZIP code

## Catatan
API key tidak disimpan di repository. Untuk menjalankan ulang proses API, gunakan environment variable atau input manual pada notebook.