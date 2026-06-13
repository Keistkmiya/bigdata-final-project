import os
import json
from pathlib import Path

import requests
import pandas as pd


API_BASE_URL = "https://developer.nrel.gov/api/alt-fuel-stations/v1.json"

PROJECT_DIR = Path("bigdata_final_project")
RAW_DIR = PROJECT_DIR / "raw"
RAW_DIR.mkdir(parents=True, exist_ok=True)


def extract_nrel_ev_stations():
    api_key = os.getenv("NREL_API_KEY")

    if not api_key:
        raise ValueError(
            "NREL_API_KEY belum tersedia. "
            "Set environment variable NREL_API_KEY terlebih dahulu."
        )

    params = {
        "api_key": api_key,
        "fuel_type": "ELEC",
        "state": "WA",
        "limit": "all"
    }

    response = requests.get(API_BASE_URL, params=params, timeout=60)
    response.raise_for_status()

    data = response.json()

    output_json_path = RAW_DIR / "nrel_ev_stations_raw.json"
    output_csv_path = RAW_DIR / "nrel_ev_stations_raw.csv"

    with open(output_json_path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=2)

    stations = data.get("fuel_stations", [])
    stations_df = pd.json_normalize(stations)
    stations_df.to_csv(output_csv_path, index=False)

    print("NREL EV charging station data berhasil diekstrak.")
    print("Total rows:", len(stations_df))
    print("JSON output:", output_json_path)
    print("CSV output :", output_csv_path)


if __name__ == "__main__":
    extract_nrel_ev_stations()