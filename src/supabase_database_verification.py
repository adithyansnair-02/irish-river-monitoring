#MY CONTRIBUTION:I checked the number of water-level and rainfall records and reviewed sample records stored in Supabase.
#AI ASSISTANCE:ChatGPT helped implement the Supabase connection and SQL queries for retrieving database records.
import os
import psycopg2
from pathlib import Path
from dotenv import load_dotenv

# Load the database connection details
project_root = Path(__file__).resolve().parent.parent
load_dotenv(project_root / ".env")

database_url = os.getenv("SUPABASE_DB_URL")

if not database_url:
    raise ValueError("Supabase connection string not found!")

# Connect to Supabase
connection = psycopg2.connect(database_url)
cursor = connection.cursor()

# Check water-level records
cursor.execute("SELECT COUNT(*) FROM water_levels")
water_count = cursor.fetchone()[0]

# Check rainfall records
cursor.execute("SELECT COUNT(*) FROM rainfall")
rainfall_count = cursor.fetchone()[0]

# Display the results
print("SUPABASE DATABASE VERIFICATION")
print("--------------------------------")
print("Water-level records:", water_count)
print("Rainfall records:", rainfall_count)

# Display a sample water-level record
cursor.execute("""
    SELECT station_name, station_id, water_level, timestamp
    FROM water_levels
    LIMIT 3
""")

print("\nSample water-level records:")
for row in cursor.fetchall():
    print(row)

# Display a sample rainfall record
cursor.execute("""
    SELECT station_name, station_id, rainfall, timestamp
    FROM rainfall
    LIMIT 3
""")

print("\nSample rainfall records:")
for row in cursor.fetchall():
    print(row)

# Close the connection
cursor.close()
connection.close()

print("\nVerification completed!")