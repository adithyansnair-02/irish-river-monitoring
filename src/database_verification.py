#AI ASSISTANCE : ChatGPT helped implement the SQLite connection and SQL queries used to retrieve database records.
#MY CONTRIBUTION : I displayed and reviewed sample water-level and rainfall records to check the stored database data.
import sqlite3

print("Irish River Monitoring System")
print("Verifying database records...")


# Connect to the SQLite database
connection = sqlite3.connect("database/river_monitoring.db")

# Create a cursor
cursor = connection.cursor()


# Check OPW water-level records
cursor.execute("SELECT * FROM water_levels LIMIT 5")

water_records = cursor.fetchall()

print("\nOPW Water-Level Records")

for record in water_records:
    print(record)


# Check Met Éireann rainfall records
cursor.execute("SELECT * FROM rainfall LIMIT 5")

rainfall_records = cursor.fetchall()

print("\nMet Éireann Rainfall Records")

for record in rainfall_records:
    print(record)


# Close the database connection
connection.close()

print("\nDatabase verification completed!")