# Dashboard Analitik Big Data

## Judul Dashboard
Washington Electric Vehicle and Charging Infrastructure Analytics Dashboard

## Tool Dashboard
Dashboard direkomendasikan dibuat menggunakan **Power BI**.

## Sumber Data
Data dashboard berasal dari data warehouse SQLite dan hasil export view analitik.

- SQLite Warehouse:
  `/content/bigdata_final_project/warehouse/ev_bigdata_warehouse.db`

- Folder dataset dashboard:
  `/content/bigdata_final_project/dashboard/dashboard_datasets`

## Dataset Dashboard

File CSV yang digunakan:

1. `vw_dashboard_kpi.csv`
   - Digunakan untuk KPI cards.

2. `vw_dashboard_ev_trend_by_year.csv`
   - Digunakan untuk line chart tren kendaraan listrik berdasarkan model year.

3. `vw_dashboard_ev_type_distribution.csv`
   - Digunakan untuk donut chart distribusi tipe kendaraan BEV dan PHEV.

4. `vw_dashboard_top_make.csv`
   - Digunakan untuk bar chart merek kendaraan listrik terbanyak.

5. `vw_dashboard_top_city.csv`
   - Digunakan untuk bar chart kota dengan populasi kendaraan listrik tertinggi.

6. `vw_dashboard_charging_infrastructure.csv`
   - Digunakan untuk column chart tingkat infrastruktur charging.

7. `vw_dashboard_zip_charging_gap.csv`
   - Digunakan untuk tabel ZIP code dengan rasio kendaraan terhadap charger tertinggi.

8. `vw_dashboard_county_bev_ratio.csv`
   - Digunakan untuk bar chart rasio BEV berdasarkan county.

## KPI Dashboard

KPI yang ditampilkan:

- Total EV Records
- Unique EV Count
- Total Cities
- Total Counties
- Average Electric Range
- Average Vehicles per Charger

## Visualisasi Dashboard

Visualisasi utama:

1. EV Trend by Model Year
   - Chart: Line Chart
   - Axis: model_year
   - Value: total_vehicles

2. EV Type Distribution
   - Chart: Donut Chart
   - Category: electric_vehicle_type
   - Value: total_vehicles

3. Top Vehicle Make
   - Chart: Bar Chart
   - Axis: make
   - Value: total_vehicles

4. Top City by EV Population
   - Chart: Bar Chart
   - Axis: city
   - Value: total_vehicles

5. Charging Infrastructure Level
   - Chart: Column Chart
   - Axis: charging_infrastructure_level
   - Value: total_vehicle_records

6. Charging Gap by ZIP Code
   - Chart: Table
   - Columns:
     - postal_code
     - city
     - county
     - total_vehicles_by_zip
     - station_count
     - total_chargers
     - vehicles_per_charger
     - charging_infrastructure_level

7. BEV Ratio by County
   - Chart: Bar Chart
   - Axis: county
   - Value: bev_ratio

## Filter Interaktif

Filter yang disarankan:

- model_year
- county
- city
- make
- electric_vehicle_type
- charging_infrastructure_level

## Langkah Implementasi di Power BI

1. Buka Power BI Desktop.
2. Pilih **Get Data**.
3. Pilih **Text/CSV**.
4. Import semua file CSV dari folder:
   `/content/bigdata_final_project/dashboard/dashboard_datasets`
5. Buat KPI cards dari file `vw_dashboard_kpi.csv`.
6. Buat visualisasi sesuai rancangan dashboard.
7. Tambahkan slicer/filter untuk model year, county, city, make, electric vehicle type, dan charging infrastructure level.
8. Simpan file Power BI ke folder:
   `bigdata_final_project/dashboard/`

## Kesesuaian dengan Requirement

Dashboard memenuhi requirement:

- Terhubung dengan data warehouse melalui view hasil warehouse.
- Menampilkan KPI utama.
- Menampilkan tren berbasis waktu.
- Menampilkan distribusi dan perbandingan data.
- Menyediakan filter interaktif untuk eksplorasi data.
