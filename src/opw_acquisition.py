#AI: API acquisition, data extraction,JSON storage and validation code was developed
#MY CONTRIBUTION:I selected three River Shannon stations using their OPW IDs,I added checks to identify missing data values.
import requests
from datetime import datetime, timezone

print("Irish River Monitoring System")
print("Connecting to OPW data source...")

#Send request to OPW API
url = "https://waterlevel.ie/geojson/latest/"

response = requests.get(url)

print("Status code:", response.status_code)

#Lets see the data OPW returned
data = response.json()

print("Response received successfully!")
print("Number of features:", len(data["features"]))

#Inspecting the one feature
print(data["features"][0])

#Extracting the water-level records (DATA FILTERING: 466 instead of 2036)
water_level_features = []
for feature in data["features"]:
    properties = feature["properties"]

    if properties["sensor_ref"] == "0001":
        water_level_features.append(feature)
print("Water-level records:", len(water_level_features))

#Extract useful information (info means the six fields)
water_level_readings = []

for feature in data["features"]:
    properties = feature["properties"]

    if properties["sensor_ref"] == "0001":
        reading = {
            "station": properties["station_name"],
            "station_id": properties["station_ref"],
            "water_level": float(properties["value"]),
            "timestamp": properties["datetime"],
            "latitude": feature["geometry"]["coordinates"][1],
            "longitude": feature["geometry"]["coordinates"][0]
        }

        water_level_readings.append(reading)

print("Total water-level readings:", len(water_level_readings))
print("First reading:", water_level_readings[0])

# Check for missing values

missing_station = 0
missing_water_level = 0
missing_timestamp = 0

for reading in water_level_readings:

    if not reading["station"]:
        missing_station += 1

    if reading["water_level"] is None:
        missing_water_level += 1

    if not reading["timestamp"]:
        missing_timestamp += 1

print("Missing station names:", missing_station)
print("Missing water levels:", missing_water_level)
print("Missing timestamps:", missing_timestamp)

# Check for duplicate readings

seen_readings = set()
duplicate_count = 0

for reading in water_level_readings:
    reading_key = (
        reading["station_id"],
        reading["timestamp"],
        reading["water_level"]
    )

    if reading_key in seen_readings:
        duplicate_count += 1
    else:
        seen_readings.add(reading_key)

print("Duplicate readings:", duplicate_count)

import json
# Save OPW water-level readings

with open("data/opw_water_levels.json", "w") as file:
    json.dump(water_level_readings, file, indent=4)

print("OPW data saved successfully!")

# Selecting three stations...

print("\nAvailable OPW stations:")

for reading in water_level_readings:
    print(reading["station"], "-", reading["station_id"])

#Checking the latest readings
selected_stations = [
    "0000026027",
    "0000026028",
    "0000025017"
]

print("\nSelected Shannon stations:")

for reading in water_level_readings:
    if reading["station_id"] in selected_stations:
        print(reading)
# Validate OPW water-level records for missing values

missing_station = 0
missing_timestamp = 0
missing_water_level = 0

for record in water_level_readings:

    if record["station_id"] is None:
        missing_station += 1

    if record["timestamp"] is None:
        missing_timestamp += 1

    if record["water_level"] is None:
        missing_water_level += 1

# Display validation results
print("\nOPW Data Validation Results")
print("Missing station IDs:", missing_station)
print("Missing timestamps:", missing_timestamp)
print("Missing water levels:", missing_water_level)

# Check for duplicate OPW water-level records

seen_records = set()
duplicate_count = 0

for record in water_level_readings:

    # Create a unique key using station ID and timestamp
    record_key = (record["station_id"], record["timestamp"])

    if record_key in seen_records:
        duplicate_count += 1
    else:
        seen_records.add(record_key)

# Display duplicate checking results
print("\nOPW Duplicate Checking Results")
print("Duplicate records:", duplicate_count)

# Check for negative and invalid water-level values

negative_water_levels = 0
invalid_water_levels = 0

for record in water_level_readings:

    try:
        water_level = float(record["water_level"])

        if water_level < 0:
            negative_water_levels += 1

    except (ValueError, TypeError):
        invalid_water_levels += 1

# Display water-level validation results
print("\nOPW Water-Level Validation Results")
print("Negative water levels:", negative_water_levels)
print("Invalid water levels:", invalid_water_levels)

# Identify records with negative water-level values

print("\nNegative Water-Level Records")

for record in water_level_readings:

    if float(record["water_level"]) < 0:
        print(record)

# Validate water levels for the selected Shannon stations

selected_stations = [
    "0000026027",  # Athlone
    "0000026028",  # Shannonbridge
    "0000025017"   # Banagher
]

print("\nSelected Shannon Station Validation")

for record in water_level_readings:

    if record["station_id"] in selected_stations:

        water_level = float(record["water_level"])

        print(
            record["station"],
            "- Water level:",
            water_level
        )

        if water_level < 0:
            print("Warning: Negative water-level reading detected!")

        # Check the timestamps of selected Shannon station readings

print("\nShannon Station Timestamp Validation")

for record in water_level_readings:

    if record["station_id"] in selected_stations:

        print(
            record["station"],
            "- Reading timestamp:",
            record["timestamp"]
        )
# Check whether selected station readings are older than 30 minutes

print("\nShannon Station Freshness Check")

current_time = datetime.now(timezone.utc)

for record in water_level_readings:

    if record["station_id"] in selected_stations:

        # Convert the reading timestamp into a datetime object
        reading_time = datetime.fromisoformat(
            record["timestamp"].replace("Z", "+00:00")
        )

        # Calculate how old the reading is
        age = current_time - reading_time
        age_minutes = age.total_seconds() / 60

        print(record["station"], "- Age:", round(age_minutes, 1), "minutes")

        # Flag readings older than 30 minutes
        if age_minutes > 30:
            print("WARNING: This reading may be stale!")
        else:
            print("Reading is recent.")
            