#AI ASSISTANCE:ChatGPT helped implement the Supabase connection using PostgreSQL and environment variables.
#MY CONTRIBUTION:I tested the Supabase connection and checked whether the database connection was successful.
import os
import psycopg2
from dotenv import load_dotenv

print("Irish River Monitoring System")
print("Testing Supabase connection...")

# Load database credentials from the .env file
load_dotenv()

# Read the Supabase connection string
database_url = os.getenv("SUPABASE_DB_URL")

# Check whether the connection string exists
if not database_url:
    print("Error: Supabase connection string not found!")
    exit()

try:
    # Connect Python to the Supabase PostgreSQL database
    connection = psycopg2.connect(database_url)

    print("Supabase connection successful!")

    # Close the database connection
    connection.close()

except Exception as error:
    print("Connection failed:", error)