#AI ASSISTANCE:ChatGPT helped implement the Supabase connectionand SQL commands for creating the database tables.
#MY CONTRIBUTION:I ran the database setup and checked that the water_levels and rainfall tables were created in Supabase.

import os
import psycopg2
from pathlib import Path
from dotenv import load_dotenv

# Locate and load the project's .env file
project_root = Path(__file__).resolve().parent.parent
load_dotenv(project_root / ".env")

# Read the Supabase connection string
database_url = os.getenv("SUPABASE_DB_URL")

if not database_url:
    raise ValueError("Supabase connection string not found!")

# Connect to Supabase PostgreSQL
connection = psycopg2.connect(database_url)
cursor = connection.cursor()

# Create the water levels table
cursor.execute("""
CREATE TABLE IF NOT EXISTS water_levels (
    id SERIAL PRIMARY KEY,
    station_name TEXT,
    station_id TEXT NOT NULL,
    water_level DOUBLE PRECISION,
    timestamp TIMESTAMPTZ NOT NULL,
    latitude DOUBLE PRECISION,
    longitude DOUBLE PRECISION,
    UNIQUE (station_id, timestamp)
);
""")

# Create the rainfall table
cursor.execute("""
CREATE TABLE IF NOT EXISTS rainfall (
    id SERIAL PRIMARY KEY,
    station_name TEXT,
    station_id TEXT NOT NULL,
    rainfall DOUBLE PRECISION,
    timestamp TIMESTAMPTZ NOT NULL,
    parameter TEXT,
    UNIQUE (station_id, timestamp)
);
""")

# Save the changes
connection.commit()

# Close the database connection
cursor.close()
connection.close()

print("Supabase database tables created successfully!")