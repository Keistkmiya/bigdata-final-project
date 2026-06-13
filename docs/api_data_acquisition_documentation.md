# Dokumentasi Data Acquisition API

## Sumber API
Dataset 2 diambil dari API NREL Alternative Fuel Stations.

## Endpoint
```text
https://developer.nrel.gov/api/alt-fuel-stations/v1.json
```

## Parameter yang Digunakan
```text
fuel_type=ELEC
state=WA
limit=all
```

## Tujuan Pengambilan Data
API digunakan untuk mengambil data charging station kendaraan listrik di Washington State.
Data ini kemudian digunakan sebagai sumber informasi infrastruktur pengisian kendaraan listrik.

## Script Data Acquisition
Script pengambilan data API disimpan pada:

```text
scripts/api_extract_nrel.py
```

## Keamanan Credential
API key tidak ditulis langsung di dalam script dan tidak disimpan di repository.
Script membaca API key dari environment variable:

```text
NREL_API_KEY
```

## Cara Menjalankan Script

### Windows PowerShell
```powershell
$env:NREL_API_KEY="YOUR_API_KEY"
python scripts/api_extract_nrel.py
```

### Linux / Google Colab
```bash
export NREL_API_KEY='YOUR_API_KEY'
python scripts/api_extract_nrel.py
```

## Output
Script menghasilkan file:

```text
raw/nrel_ev_stations_raw.json
raw/nrel_ev_stations_raw.csv
```

## Catatan
Pada notebook utama, data API yang sudah diambil kemudian diproses melalui tahap augmentation agar memenuhi requirement minimal 100,000 baris.