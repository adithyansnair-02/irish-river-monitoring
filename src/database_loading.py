#AI ASSISTANCE:ChatGPT helped implement JSON data loading,SQL insert statements and SQLite database operations.
#MY CONTRIBUTION:I checked the number of water-level and rainfall,records successfully stored in the database.
import sqlite3
import json

print("Irish River Monitoring System")
print("Loading data into SQLite database...")


# Connect to the SQLite database
connection = sqlite3.connect("database/river_monitoring.db")

# Create a cursor to execute SQL commands
cursor = connection.cursor()


# -----------------------------------------
# 1. Load OPW water-level JSON data
# -----------------------------------------

with open("data/opw_water_levels.json", "r") as file:
    water_level_data = json.load(file)

print("OPW records loaded from JSON:", len(water_level_data))




# Insert OPW records into the database
for record in water_level_data:

    cursor.execute("""
        INSERT OR IGNORE INTO water_levels (
            station_name,
            station_id,
            water_level,
            timestamp,
            latitude,
            longitude
        )
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        record["station"],
        record["station_id"],
        record["water_level"],
        record["timestamp"],
        record["latitude"],
        record["longitude"]
    ))


# -----------------------------------------
# 2. Load Met Éireann rainfall JSON data
# -----------------------------------------

with open("data/met_rainfall.json", "r") as file:
    rainfall_data = json.load(file)

print("Met Éireann records loaded from JSON:", len(rainfall_data))


# Insert rainfall records into the database
for record in rainfall_data:

    cursor.execute("""
        INSERT OR IGNORE INTO rainfall (
            station_name,
            station_id,
            rainfall,
            timestamp,
            parameter
        )
        VALUES (?, ?, ?, ?, ?)
    """, (
        record["station_name"],
        record["station_id"],
        record["rainfall"],
        record["timestamp"],
        record["parameter"]
    ))


# -----------------------------------------
# 3. Save database changes
# -----------------------------------------

connection.commit()


# -----------------------------------------
# 4. Check the number of stored records
# -----------------------------------------

cursor.execute("SELECT COUNT(*) FROM water_levels")
water_count = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(*) FROM rainfall")
rainfall_count = cursor.fetchone()[0]


print("\nDatabase Loading Results")
print("Water-level records stored:", water_count)
print("Rainfall records stored:", rainfall_count)


# Close the database connection
connection.close()

print("\nDatabase loading completed!")
