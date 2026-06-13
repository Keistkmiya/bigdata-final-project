# Dashboard Design Specification

## Dashboard Title
Washington Electric Vehicle and Charging Infrastructure Analytics Dashboard

## Data Source
- SQLite Warehouse: `/content/bigdata_final_project/warehouse/ev_bigdata_warehouse.db`
- Export Folder: `/content/bigdata_final_project/dashboard/dashboard_datasets`

## KPI Cards
- Total EV Records dari `vw_dashboard_kpi` field `total_ev_records`
- Unique EV Count dari `vw_dashboard_kpi` field `unique_ev_count`
- Total Cities dari `vw_dashboard_kpi` field `total_cities`
- Total Counties dari `vw_dashboard_kpi` field `total_counties`
- Average Electric Range dari `vw_dashboard_kpi` field `avg_electric_range`
- Average Vehicles per Charger dari `vw_dashboard_kpi` field `avg_vehicles_per_charger`

## Visualizations

### EV Trend by Model Year
- Chart Type: Line Chart
- Source View: `vw_dashboard_ev_trend_by_year`
- Purpose: Menampilkan tren jumlah kendaraan listrik berdasarkan tahun model.

### EV Type Distribution
- Chart Type: Donut Chart / Pie Chart
- Source View: `vw_dashboard_ev_type_distribution`
- Purpose: Menampilkan proporsi BEV dan PHEV.

### Top Vehicle Make
- Chart Type: Bar Chart
- Source View: `vw_dashboard_top_make`
- Purpose: Menampilkan merek kendaraan listrik paling dominan.

### Top City by EV Population
- Chart Type: Bar Chart
- Source View: `vw_dashboard_top_city`
- Purpose: Menampilkan kota dengan populasi kendaraan listrik tertinggi.

### Charging Infrastructure Level
- Chart Type: Column Chart
- Source View: `vw_dashboard_charging_infrastructure`
- Purpose: Membandingkan jumlah kendaraan berdasarkan tingkat infrastruktur charging.

### Charging Gap by ZIP Code
- Chart Type: Table
- Source View: `vw_dashboard_zip_charging_gap`
- Purpose: Mengidentifikasi ZIP code dengan kebutuhan charger tinggi.

### BEV Ratio by County
- Chart Type: Bar Chart
- Source View: `vw_dashboard_county_bev_ratio`
- Purpose: Membandingkan rasio kendaraan BEV antar county.

## Interactive Filters
- model_year
- county
- city
- make
- electric_vehicle_type
- charging_infrastructure_level

## Requirement Mapping
Dashboard ini memenuhi kebutuhan:
- KPI
- Tren berbasis waktu
- Distribusi dan perbandingan data
- Filter interaktif
