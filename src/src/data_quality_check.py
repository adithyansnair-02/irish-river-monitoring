import pandas as pd

# Load the combined dataset
df = pd.read_csv("data/shannon_river_rainfall_ml_dataset.csv")

# Convert timestamp
df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True)

print("\n--- DATASET INFORMATION ---")
print(df.info())

print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

print("\n--- DUPLICATE RECORDS ---")
print(
    df.duplicated(
        subset=["station_id", "timestamp"]
    ).sum()
)

print("\n--- RECORDS PER STATION ---")
print(df.groupby("station_name").size())

print("\n--- PREDICTION TARGET AVAILABILITY ---")
print("30-minute targets:",
      df["water_level_30min_ahead"].notna().sum())

print("60-minute targets:",
      df["water_level_60min_ahead"].notna().sum())

print("\n--- RAINFALL OBSERVATION AGE ---")
age_columns = [
    "gurteen_rainfall_age_minutes",
    "mount_dillon_rainfall_age_minutes",
    "mullingar_rainfall_age_minutes"
]

print(df[age_columns].describe())

print("\nData quality validation completed.")

import pandas as pd

df = pd.read_csv(
    "data/shannon_river_rainfall_ml_dataset.csv"
)

df["timestamp"] = pd.to_datetime(
    df["timestamp"], utc=True
)

for station, group in df.groupby("station_name"):

    group = group.sort_values("timestamp")

    gaps = group["timestamp"].diff().dt.total_seconds() / 60

    print("\nStation:", station)

    print("Total records:", len(group))

    print("Average time gap (minutes):", gaps.mean())

    print("Minimum time gap (minutes):", gaps.min())

    print("Maximum time gap (minutes):", gaps.max())

    print(
        "30-minute targets available:",
        group["water_level_30min_ahead"].notna().sum()
    )

    print(
        "60-minute targets available:",
        group["water_level_60min_ahead"].notna().sum()
    )
