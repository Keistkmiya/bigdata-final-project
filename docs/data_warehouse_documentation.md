# Dokumentasi Database / Data Warehouse

## Nama Data Warehouse
EV Big Data Warehouse

## Teknologi
SQLite

## Lokasi File Database
`warehouse/ev_bigdata_warehouse.db`

## Desain Schema
Data warehouse menggunakan pendekatan **star schema**.

### Tabel Fakta
- `fact_ev_population`

### Tabel Dimensi
- `dim_location`
- `dim_vehicle`
- `dim_time`
- `dim_charging_infrastructure`

## Relasi Star Schema

```text
dim_location                  dim_vehicle
      \                         /
       \                       /
        \                     /
          fact_ev_population
        /          |          \
       /           |           \
dim_time    dim_charging_infrastructure
```

## Primary Key
- `fact_ev_population.dol_vehicle_id`
- `dim_location.location_key`
- `dim_vehicle.vehicle_key`
- `dim_time.time_key`
- `dim_charging_infrastructure.charging_infrastructure_key`

## Foreign Key pada Fact Table
- `fact_ev_population.location_key` ke `dim_location.location_key`
- `fact_ev_population.vehicle_key` ke `dim_vehicle.vehicle_key`
- `fact_ev_population.time_key` ke `dim_time.time_key`
- `fact_ev_population.charging_infrastructure_key` ke `dim_charging_infrastructure.charging_infrastructure_key`

## Jumlah Baris Tiap Tabel

| table_name | total_rows |
| --- | --- |
| fact_ev_population | 285822 |
| dim_location | 4509 |
| dim_vehicle | 243 |
| dim_time | 12 |
| dim_charging_infrastructure | 1159 |
| raw_elt_ev_population | 285822 |
| raw_elt_nrel_stations_augmented | 100000 |
| elt_ev_enriched_analytics | 285822 |

## Struktur Tabel
Detail struktur tabel disimpan pada file:

`docs/warehouse_table_structure.csv`

File tersebut berisi nama tabel, nama kolom, tipe data, primary key, dan status not null.

## Catatan
Dokumentasi ini digunakan untuk menjelaskan desain database/data warehouse, struktur tabel, serta relasi star schema pada project Big Data.
# Query SQL Analitik

Bagian ini berisi query SQL analitik yang digunakan untuk verifikasi dan eksplorasi data pada data warehouse.

## Query 1 - Total Rows Fact

```sql
SELECT COUNT(*) AS total_ev_records
FROM fact_ev_population;
```

## Query 2 - EV Count by Model Year

```sql
SELECT 
    dt.model_year,
    COUNT(*) AS total_vehicles
FROM fact_ev_population f
JOIN dim_time dt 
    ON f.time_key = dt.time_key
GROUP BY dt.model_year
ORDER BY dt.model_year;
```

## Query 3 - Top 10 Vehicle Make

```sql
SELECT 
    dv.make,
    COUNT(*) AS total_vehicles
FROM fact_ev_population f
JOIN dim_vehicle dv 
    ON f.vehicle_key = dv.vehicle_key
GROUP BY dv.make
ORDER BY total_vehicles DESC
LIMIT 10;
```

## Query 4 - EV Type Distribution

```sql
SELECT 
    dv.electric_vehicle_type,
    COUNT(*) AS total_vehicles,
    ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM fact_ev_population), 2) AS percentage
FROM fact_ev_population f
JOIN dim_vehicle dv 
    ON f.vehicle_key = dv.vehicle_key
GROUP BY dv.electric_vehicle_type
ORDER BY total_vehicles DESC;
```

## Query 5 - Top 10 City by EV Population

```sql
SELECT 
    dl.city,
    dl.county,
    COUNT(*) AS total_vehicles
FROM fact_ev_population f
JOIN dim_location dl 
    ON f.location_key = dl.location_key
GROUP BY dl.city, dl.county
ORDER BY total_vehicles DESC
LIMIT 10;
```

## Query 6 - Average Electric Range by Make

```sql
SELECT 
    dv.make,
    ROUND(AVG(f.electric_range), 2) AS avg_electric_range,
    COUNT(*) AS total_vehicles
FROM fact_ev_population f
JOIN dim_vehicle dv 
    ON f.vehicle_key = dv.vehicle_key
GROUP BY dv.make
HAVING total_vehicles >= 100
ORDER BY avg_electric_range DESC
LIMIT 10;
```

## Query 7 - Charging Infrastructure by Level

```sql
SELECT 
    dci.charging_infrastructure_level,
    COUNT(*) AS total_vehicle_records,
    ROUND(AVG(dci.total_chargers), 2) AS avg_total_chargers,
    ROUND(AVG(f.vehicles_per_charger), 2) AS avg_vehicles_per_charger
FROM fact_ev_population f
JOIN dim_charging_infrastructure dci 
    ON f.charging_infrastructure_key = dci.charging_infrastructure_key
GROUP BY dci.charging_infrastructure_level
ORDER BY total_vehicle_records DESC;
```

## Query 8 - Top 10 ZIP Vehicle vs Charger Ratio

```sql
SELECT 
    dl.postal_code,
    dl.city,
    dl.county,
    MAX(f.vehicle_count_by_zip) AS total_vehicles_by_zip,
    MAX(dci.total_chargers) AS total_chargers,
    ROUND(MAX(f.vehicles_per_charger), 2) AS vehicles_per_charger
FROM fact_ev_population f
JOIN dim_location dl 
    ON f.location_key = dl.location_key
JOIN dim_charging_infrastructure dci 
    ON f.charging_infrastructure_key = dci.charging_infrastructure_key
GROUP BY dl.postal_code, dl.city, dl.county
ORDER BY vehicles_per_charger DESC
LIMIT 10;
```

## Query 9 - BEV Ratio by County

```sql
SELECT 
    dl.county,
    COUNT(*) AS total_vehicles,
    SUM(dv.is_bev) AS total_bev,
    SUM(dv.is_phev) AS total_phev,
    ROUND(SUM(dv.is_bev) * 1.0 / COUNT(*), 4) AS bev_ratio
FROM fact_ev_population f
JOIN dim_location dl 
    ON f.location_key = dl.location_key
JOIN dim_vehicle dv 
    ON f.vehicle_key = dv.vehicle_key
GROUP BY dl.county
HAVING total_vehicles >= 100
ORDER BY bev_ratio DESC
LIMIT 10;
```

## Query 10 - Vehicle Age Distribution

```sql
SELECT 
    f.vehicle_age,
    COUNT(*) AS total_vehicles
FROM fact_ev_population f
GROUP BY f.vehicle_age
ORDER BY f.vehicle_age;
```
