# AI : ChatGPT helped me implement the Met Éireann API connection,retrieve rainfall data and handle API pagination.
# MY CONTRIBUTION : I selected Gurteen, Mount Dillon and Mullingar as the rainfall monitoring stations for the project, Missing value validation.


import requests
import json
from datetime import datetime, timedelta, timezone

# Display the project name
print("Irish River Monitoring System")
print("Connecting to Met Éireann data source...")
#

# Store the names and IDs of our selected rainfall stations
stations = {
    "Gurteen": 15,
    "Mount Dillon": 10,
    "Mullingar": 1
}


# Calculate the time range for the latest 48 hours
end_time = datetime.now(timezone.utc)
start_time = end_time - timedelta(hours=48)

# Convert the dates into the format required by the API
datetime_range = (
    start_time.strftime("%Y-%m-%dT%H:%M:%SZ")
    + "/"
    + end_time.strftime("%Y-%m-%dT%H:%M:%SZ")
)


# Create an empty list to store rainfall records
rainfall_records = []


# Loop through each selected weather station
for name, station_id in stations.items():

    print(f"\nCollecting rainfall data from {name}...")

    # Build the API URL using the station ID
    url = (
        "https://opendata2.met.ie/edr/collections/"
        f"observations-swob-nrt-60min/locations/{station_id}"
    )

    # Set the API request parameters
    params = {
        "datetime": datetime_range,
        "f": "json"
    }

    # Send a request to the Met Éireann API
    response = requests.get(url, params=params, timeout=30)

    # Display the HTTP response status
    print("Status code:", response.status_code)

    # Stop if the API request was unsuccessful
    response.raise_for_status()

    # Convert the API response into JSON format
    met_data = response.json()

    # Display the total number of observations received
    print("Total observations:", met_data["count"])

    # Check whether the API provides another page of results
    print("Pagination links:", met_data.get("links", []))    

    # Count the rainfall readings for this station
    station_rainfall = 0

    # Keep processing pages while more pages are available
    while True:

        # Display the number of observations on this page
        print("Observations on this page:", met_data.get("count", 0))

        # Examine each observation on the current page
        for item in met_data.get("items", []):

            # Select only rainfall observations
            if item.get("parameter_name") == "precipitation_amount":

                # Create a record containing rainfall information
                record = {
                    "station_name": name,
                    "station_id": station_id,
                    "timestamp": item["observed_at"],
                    "rainfall": item["value_num"],
                    "parameter": item["parameter_name"]
                }

                # Add the record to the main rainfall list
                rainfall_records.append(record)

                # Increase the rainfall reading count
                station_rainfall += 1

        # Look for the next page
        next_link = None

        for link in met_data.get("links", []):
            if link.get("rel") == "next":
                next_link = link.get("href")
                break

        # Stop if there are no more pages
        if next_link is None:
            break

        # Request the next page
        response = requests.get(next_link, timeout=30)
        print("Next page status:", response.status_code)
        response.raise_for_status()

        # Convert the next page into JSON
        met_data = response.json()

    # Display the total rainfall readings for this station
    print("Rainfall readings:", station_rainfall)

# Save all collected rainfall records into a JSON file
with open("data/met_rainfall.json", "w") as file:

    json.dump(rainfall_records, file, indent=4)


# Display the final acquisition summary
print("\n--------------------------------")
print("Met Éireann acquisition completed!")
print("Total rainfall records:", len(rainfall_records))
print("Data saved to data/met_rainfall.json")

# Validate rainfall records for missing values

missing_station = 0
missing_timestamp = 0
missing_rainfall = 0

for record in rainfall_records:

    if record["station_id"] is None:
        missing_station += 1

    if record["timestamp"] is None:
        missing_timestamp += 1

    if record["rainfall"] is None:
        missing_rainfall += 1

# Display validation results
print("\nData Validation Results")
print("Missing station IDs:", missing_station)
print("Missing timestamps:", missing_timestamp)
print("Missing rainfall values:", missing_rainfall)

# Check for duplicate rainfall records

seen_records = set()
duplicate_count = 0

for record in rainfall_records:

    # Create a unique key using station ID and timestamp
    record_key = (record["station_id"], record["timestamp"])

    if record_key in seen_records:
        duplicate_count += 1
    else:
        seen_records.add(record_key)

# Display duplicate checking results
print("\nDuplicate Checking Results")
print("Duplicate records:", duplicate_count)

# Check for invalid or negative rainfall values

negative_rainfall = 0
invalid_rainfall = 0

for record in rainfall_records:

    try:
        rainfall_value = float(record["rainfall"])

        if rainfall_value < 0:
            negative_rainfall += 1

    except (ValueError, TypeError):
        invalid_rainfall += 1

# Display rainfall validation results
print("\nRainfall Value Validation Results")
print("Negative rainfall values:", negative_rainfall)
print("Invalid rainfall values:", invalid_rainfall)

