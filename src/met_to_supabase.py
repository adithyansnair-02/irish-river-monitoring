# MY CONTRIBUTION:I selected Gurteen, Mount Dillon and Mullingar as the rainfall monitoring stations for the project.
import os
import requests
import psycopg2
from datetime import datetime, timedelta, timezone
from pathlib import Path
from dotenv import load_dotenv

# Load Supabase credentials
project_root = Path(__file__).resolve().parent.parent
load_dotenv(project_root / ".env")

database_url = os.getenv("SUPABASE_DB_URL")

if not database_url:
    raise ValueError("Supabase connection string not found!")

# Selected Met Éireann rainfall stations
stations = {
    "Gurteen": 15,
    "Mount Dillon": 10,
    "Mullingar": 1
}

# Calculate the latest 48-hour period
end_time = datetime.now(timezone.utc)
start_time = end_time - timedelta(hours=48)

datetime_range = (
    start_time.strftime("%Y-%m-%dT%H:%M:%SZ")
    + "/"
    + end_time.strftime("%Y-%m-%dT%H:%M:%SZ")
)

rainfall_records = []

# Collect rainfall observations from each station
for name, station_id in stations.items():

    print(f"\nCollecting rainfall from {name}...")

    url = (
        "https://opendata2.met.ie/edr/collections/"
        f"observations-swob-nrt-60min/locations/{station_id}"
    )

    params = {
        "datetime": datetime_range,
        "f": "json"
    }

    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()

    met_data = response.json()
    station_count = 0

    # Process all API pages
    while True:

        for item in met_data.get("items", []):

            # Keep rainfall observations only
            if (
                item.get("parameter_name") == "precipitation_amount"
                and item.get("value_num") is not None
            ):

                record = {
                    "station_name": name,
                    "station_id": str(station_id),
                    "timestamp": item["observed_at"],
                    "rainfall": float(item["value_num"]),
                    "parameter": item["parameter_name"]
                }

                rainfall_records.append(record)
                station_count += 1

        # Find the next API page
        next_link = None

        for link in met_data.get("links", []):
            if link.get("rel") == "next":
                next_link = link.get("href")
                break

        if not next_link:
            break

        response = requests.get(next_link, timeout=30)
        response.raise_for_status()
        met_data = response.json()

    print("Rainfall readings collected:", station_count)

if not rainfall_records:
    raise ValueError("No rainfall observations were collected!")

# Connect to Supabase
connection = psycopg2.connect(database_url)
cursor = connection.cursor()

try:
    # Upload rainfall observations
    for record in rainfall_records:

        cursor.execute("""
            INSERT INTO rainfall
            (station_name, station_id, rainfall, timestamp, parameter)
            VALUES (%s, %s, %s, %s, %s)
            ON CONFLICT (station_id, timestamp) DO NOTHING
        """, (
            record["station_name"],
            record["station_id"],
            record["rainfall"],
            record["timestamp"],
            record["parameter"]
        ))

    connection.commit()

    print("\nMet Éireann upload completed!")

    # Display total stored rainfall records
    cursor.execute("SELECT COUNT(*) FROM rainfall")
    print("Total rainfall records:", cursor.fetchone()[0])

except Exception:
    connection.rollback()
    raise

finally:
    cursor.close()
    connection.close()

print("Met Éireann automated collection completed!")
