#AI ASSISTANCE:ChatGPT helped implement the automated OPW data collection, API extraction and Supabase upload process.
#MY CONTRIBUTION:I selected Athlone, Shannonbridge and Banagher for the project's automated water-level collection.
import os
import requests
import psycopg2
from datetime import datetime, timezone
from pathlib import Path
from dotenv import load_dotenv

# Load Supabase credentials
project_root = Path(__file__).resolve().parent.parent
load_dotenv(project_root / ".env")

database_url = os.getenv("SUPABASE_DB_URL")

if not database_url:
    raise ValueError("Supabase connection string not found!")

# Connect to the OPW latest water-level API
url = "https://waterlevel.ie/geojson/latest/"

response = requests.get(url, timeout=30)
response.raise_for_status()

data = response.json()

print("OPW API connected successfully!")
print("Total features:", len(data["features"]))

# Select the three Shannon river stations
selected_stations = [
    "0000026027",  # Athlone
    "0000026028",  # Shannonbridge
    "0000025017"   # Banagher
]

water_level_readings = []

# Extract water-level readings for selected stations
for feature in data["features"]:
    properties = feature["properties"]

    if (
        properties.get("sensor_ref") == "0001"
        and properties.get("station_ref") in selected_stations
    ):
        coordinates = feature["geometry"]["coordinates"]

        reading = {
            "station": properties["station_name"],
            "station_id": properties["station_ref"],
            "water_level": float(properties["value"]),
            "timestamp": properties["datetime"],
            "latitude": coordinates[1],
            "longitude": coordinates[0]
        }

        water_level_readings.append(reading)

print("Selected station readings:", len(water_level_readings))

if not water_level_readings:
    raise ValueError("No readings found for the selected stations!")

# Connect to Supabase PostgreSQL
connection = psycopg2.connect(database_url)
cursor = connection.cursor()

try:
    # Insert readings and ignore duplicate station/timestamp records
    for record in water_level_readings:
        cursor.execute("""
            INSERT INTO water_levels
            (station_name, station_id, water_level, timestamp,
             latitude, longitude)
            VALUES (%s, %s, %s, %s, %s, %s)
            ON CONFLICT (station_id, timestamp) DO NOTHING
        """, (
            record["station"],
            record["station_id"],
            record["water_level"],
            record["timestamp"],
            record["latitude"],
            record["longitude"]
        ))

    # Save all new records
    connection.commit()

    print("OPW readings uploaded to Supabase!")

    # Display total stored records
    cursor.execute("SELECT COUNT(*) FROM water_levels")
    print("Total water-level records:", cursor.fetchone()[0])

except Exception:
    connection.rollback()
    raise

finally:
    cursor.close()
    connection.close()

print("OPW automated collection completed!")
