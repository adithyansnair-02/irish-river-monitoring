#AI ASSISTED :ChatGPT helped in implement in the data integration process,including matching river and rainfall records, converting timestamps and calculating rainfall totals.
#MY CONTRIBUTION: I checked the integrated records, reviewed the output and saved the processed data into a JSON file.
import json
from datetime import datetime, timedelta, timezone

print("Irish River Monitoring System")
print("Starting data integration...")


# ------------------------------------------------
# 1. Load OPW water-level data
# ------------------------------------------------

with open("data/opw_water_levels.json", "r") as file:
    water_level_data = json.load(file)

print("OPW records loaded:", len(water_level_data))


# ------------------------------------------------
# 2. Load Met Éireann rainfall data
# ------------------------------------------------

with open("data/met_rainfall.json", "r") as file:
    rainfall_data = json.load(file)

print("Met Éireann records loaded:", len(rainfall_data))


# ------------------------------------------------
# 3. Select our three river monitoring stations
# ------------------------------------------------

selected_river_stations = [
    "0000026027",  # Athlone
    "0000026028",  # Shannonbridge
    "0000025017"   # Banagher
]


# Select our three rainfall stations
selected_rainfall_stations = [
    "Gurteen",
    "Mount Dillon",
    "Mullingar"
]


# ------------------------------------------------
# 4. Prepare timestamps
# ------------------------------------------------

def convert_timestamp(timestamp):

    # Convert timestamp text into a datetime object
    return datetime.fromisoformat(
        timestamp.replace("Z", "+00:00")
    )


# ------------------------------------------------
# 5. Create an empty list for integrated records
# ------------------------------------------------

integrated_records = []


# ------------------------------------------------
# 6. Match river readings with rainfall stations
# ------------------------------------------------

for river_record in water_level_data:

    # Only process our selected river stations
    if river_record["station_id"] not in selected_river_stations:
        continue

    # Convert the river reading timestamp
    river_time = convert_timestamp(river_record["timestamp"])

    # Examine each selected rainfall station
    for rainfall_station in selected_rainfall_stations:

        # Find rainfall records from this station
        station_records = [
            record for record in rainfall_data
            if record["station_name"] == rainfall_station
        ]

        # Keep rainfall observations at or before river reading time
        previous_rainfall = []

        for record in station_records:

            rainfall_time = convert_timestamp(record["timestamp"])

            if rainfall_time <= river_time:
                previous_rainfall.append(record)

        # Sort rainfall observations by timestamp
        previous_rainfall.sort(
            key=lambda record: convert_timestamp(record["timestamp"])
        )

        # Skip if no previous rainfall observation exists
        if not previous_rainfall:
            continue

        # Find the most recent rainfall observation
        latest_rainfall = previous_rainfall[-1]

        latest_rainfall_time = convert_timestamp(
            latest_rainfall["timestamp"]
        )

        # Calculate rainfall totals over previous time windows
        rainfall_1_hour = 0
        rainfall_3_hours = 0
        rainfall_6_hours = 0

        for record in previous_rainfall:

            record_time = convert_timestamp(record["timestamp"])
            rainfall_value = float(record["rainfall"])

            time_difference = river_time - record_time

            if time_difference <= timedelta(hours=1):
                rainfall_1_hour += rainfall_value

            if time_difference <= timedelta(hours=3):
                rainfall_3_hours += rainfall_value

            if time_difference <= timedelta(hours=6):
                rainfall_6_hours += rainfall_value

        # Create the integrated record
        integrated_record = {

            "river_station": river_record["station"],
            "river_station_id": river_record["station_id"],

            "water_level": river_record["water_level"],

            "river_timestamp": river_record["timestamp"],

            "rainfall_station": rainfall_station,

            "latest_rainfall": latest_rainfall["rainfall"],

            "rainfall_timestamp": latest_rainfall["timestamp"],

            "rainfall_1_hour": rainfall_1_hour,
            "rainfall_3_hours": rainfall_3_hours,
            "rainfall_6_hours": rainfall_6_hours
        }

        integrated_records.append(integrated_record)
# ------------------------------------------------
# 7. Validate integrated records
# ------------------------------------------------

print("\nIntegration Validation Results")

missing_water_level = 0
missing_rainfall = 0
missing_timestamp = 0

for record in integrated_records:

    if record["water_level"] is None:
        missing_water_level += 1

    if record["latest_rainfall"] is None:
        missing_rainfall += 1

    if not record["river_timestamp"] or not record["rainfall_timestamp"]:
        missing_timestamp += 1

print("Missing water levels:", missing_water_level)
print("Missing rainfall values:", missing_rainfall)
print("Missing timestamps:", missing_timestamp)


# Check for duplicate integrated records

seen_records = set()
duplicate_count = 0

for record in integrated_records:

    record_key = (
        record["river_station_id"],
        record["rainfall_station"],
        record["river_timestamp"]
    )

    if record_key in seen_records:
        duplicate_count += 1
    else:
        seen_records.add(record_key)

print("Duplicate integrated records:", duplicate_count)


# Check the age of rainfall observations

print("\nRainfall Observation Freshness Check")

for record in integrated_records:

    river_time = convert_timestamp(record["river_timestamp"])
    rainfall_time = convert_timestamp(record["rainfall_timestamp"])

    age_minutes = (river_time - rainfall_time).total_seconds() / 60

    print(
        record["river_station"],
        "+",
        record["rainfall_station"],
        "- Rainfall age:",
        round(age_minutes, 1),
        "minutes"
    )

# ------------------------------------------------
# 7. Save integrated data
# ------------------------------------------------

with open("data/integrated_river_rainfall.json", "w") as file:

    json.dump(integrated_records, file, indent=4)


# ------------------------------------------------
# 8. Display integration summary
# ------------------------------------------------

print("\n--------------------------------")
print("Data integration completed!")

print("Integrated records:", len(integrated_records))

print("Saved to: data/integrated_river_rainfall.json")


# Display one integrated record
if integrated_records:

    print("\nExample integrated record:")
    print(json.dumps(integrated_records[0], indent=4))

else:

    print("No records could be integrated.")
