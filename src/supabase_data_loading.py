#AI ASSISTANCE:ChatGPT helped implement the JSON data upload,PostgreSQL insert queries and Supabase connection.
#MY CONTRIBUTION:I also tried inserting records and checked the number of water-level and rainfall records uploaded to Supabase.
import json
import os
import psycopg2
from pathlib import Path
from dotenv import load_dotenv

# Find the project root and load database credentials
project_root = Path(__file__).resolve().parent.parent
load_dotenv(project_root / ".env")

database_url = os.getenv("SUPABASE_DB_URL")

if not database_url:
    raise ValueError("Supabase connection string not found!")

# Load the existing JSON files
with open(project_root / "data" / "opw_water_levels.json", "r") as file:
    water_data = json.load(file)

with open(project_root / "data" / "met_rainfall.json", "r") as file:
    rainfall_data = json.load(file)

# Connect to Supabase
connection = psycopg2.connect(database_url)
cursor = connection.cursor()

# Insert OPW water-level records
for record in water_data:
    cursor.execute("""
        INSERT INTO water_levels
        (station_name, station_id, water_level, timestamp, latitude, longitude)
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

# Insert Met Éireann rainfall records
for record in rainfall_data:
    cursor.execute("""
        INSERT INTO rainfall
        (station_name, station_id, rainfall, timestamp, parameter)
        VALUES (%s, %s, %s, %s, %s)
        ON CONFLICT (station_id, timestamp) DO NOTHING
    """, (
        record["station_name"],
        str(record["station_id"]),
        record["rainfall"],
        record["timestamp"],
        record["parameter"]
    ))

# Save uploaded records
connection.commit()

# Count records in both tables
cursor.execute("SELECT COUNT(*) FROM water_levels")
water_count = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(*) FROM rainfall")
rainfall_count = cursor.fetchone()[0]

print("Supabase data upload completed!")
print("Water-level records:", water_count)
print("Rainfall records:", rainfall_count)

# Close the connection
cursor.close()
connection.close()
