#AI ASSISTANCE :ChatGPT helped implement the database migration,including updating table structures and adding duplicate protection.
#MY CONTRIBUTION :I ran the database migration and checked that the updated database structure was saved successfully.


print("Database updated successfully!")
print("Duplicate protection added!")
import sqlite3

print("Updating database structure...")

# Connect to the existing database
connection = sqlite3.connect("database/river_monitoring.db")

cursor = connection.cursor()

# Create a new water-level table with duplicate protection
cursor.execute("""
CREATE TABLE water_levels_new (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    station_name TEXT,
    station_id TEXT,
    water_level REAL,
    timestamp TEXT,
    latitude REAL,
    longitude REAL,
    UNIQUE (station_id, timestamp)
)
""")

# Copy existing water-level records
cursor.execute("""
INSERT INTO water_levels_new
(station_name, station_id, water_level, timestamp, latitude, longitude)
SELECT station_name, station_id, water_level, timestamp, latitude, longitude
FROM water_levels
""")

# Replace the old table
cursor.execute("DROP TABLE water_levels")
cursor.execute("ALTER TABLE water_levels_new RENAME TO water_levels")


# Create a new rainfall table with duplicate protection
cursor.execute("""
CREATE TABLE rainfall_new (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    station_name TEXT,
    station_id INTEGER,
    rainfall REAL,
    timestamp TEXT,
    parameter TEXT,
    UNIQUE (station_id, timestamp)
)
""")

# Copy existing rainfall records
cursor.execute("""
INSERT INTO rainfall_new
(station_name, station_id, rainfall, timestamp, parameter)
SELECT station_name, station_id, rainfall, timestamp, parameter
FROM rainfall
""")

# Replace the old table
cursor.execute("DROP TABLE rainfall")
cursor.execute("ALTER TABLE rainfall_new RENAME TO rainfall")


# Save database changes
connection.commit()

connection.close()

print("Database updated successfully!")
print("Duplicate protection added!")