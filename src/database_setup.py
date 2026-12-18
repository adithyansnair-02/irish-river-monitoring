# AI ASSISTED : ChatGPT helped implement the SQLite connection,table creation and database schema.
# MY CONTRIBUTION :I checked that the database setup completed successfully and confirmed that the connection was closed.
import sqlite3

print("Irish River Monitoring System")
print("Setting up database...")

# Connect to the SQLite database
connection = sqlite3.connect("database/river_monitoring.db")

# Create a cursor to execute SQL commands
cursor = connection.cursor()

# Create a table for OPW water-level readings
cursor.execute("""
CREATE TABLE IF NOT EXISTS water_levels (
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

# Create a table for Met Éireann rainfall readings
cursor.execute("""
CREATE TABLE IF NOT EXISTS rainfall (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    station_name TEXT,
    station_id INTEGER,
    rainfall REAL,
    timestamp TEXT,
    parameter TEXT,
    UNIQUE (station_id, timestamp)
)
""")

# Save database changes
connection.commit()

# Close the database connection
connection.close()

print("Database created successfully!")