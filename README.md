# Irish River Water Level Monitoring and Rainfall Data Integration System

## 1. Project Overview

The **Irish River Water Level Monitoring and Rainfall Data Integration System** collects river water-level data from the Office of Public Works (OPW) and rainfall observations from Met Éireann.

The collected data is processed, validated and integrated to create a structured dataset combining river water levels and rainfall measurements across selected monitoring locations along the River Shannon.

### Main Activities
- Collect data from OPW and Met Éireann APIs.
- Extract relevant monitoring station observations.
- Transform and validate the collected data.
- Integrate river water-level and rainfall observations.
- Store processed data in SQLite and Supabase.
- Automate data collection using GitHub Actions.

### Project Outcome
A final processed dataset containing river water-level and rainfall observations from selected River Shannon monitoring locations.

## 2. Project Objectives

- Collect river water-level data from OPW.
- Retrieve rainfall observations from Met Éireann.
- Extract and transform relevant data.
- Validate missing values and duplicate records.
- Integrate river and rainfall observations using timestamps.
- Calculate rainfall totals over 1-hour, 3-hour and 6-hour periods.
- Store data in SQLite and Supabase.
- Automate data collection using GitHub Actions.
- Produce a final processed dataset.

## 3. Data Sources

### OPW – River Water Levels

API: https://waterlevel.ie/geojson/latest/

Selected stations:

| Station | Station ID |
|---|---|
| Athlone | 0000026027 |
| Shannonbridge | 0000026028 |
| Banagher | 0000025017 |

Water-level readings are extracted using sensor reference `0001`.
These stations were selected to collect water-level observations from different locations along the same river. This allows water-level measurements to be examined across multiple points along the River Shannon.

### Met Éireann – Rainfall

API documentation: https://opendata2.met.ie/edr/docs

Selected stations:

| Station | Station ID |
|---|---|
| Gurteen | 15 |
| Mount Dillon | 10 |
| Mullingar | 1 |

Hourly rainfall observations are collected for the latest 48 hours using the `precipitation_amount` parameter. Measurements are in millimetres (mm).

These stations provide rainfall observations from different locations in the wider Midlands region. They were selected as regional rainfall data sources for integration with the river water-level observations.

## 4. Technologies Used

- Python
- Requests
- JSON
- SQLite
- PostgreSQL
- Supabase
- psycopg2
- Pandas
- GitHub
- GitHub Actions

## 5. Project Structure

```text
irish-river-monitoring/
│
├── .github/workflows/
│   └── river_data_collection.yml
│
├── data/
│   ├── opw_water_levels.json
│   ├── met_rainfall.json
│   ├── integrated_river_rainfall.json
│   ├── integrated_river_rainfall.csv
│   └── final_processed_river_dataset.csv
│
├── database/
│   └── river_monitoring.db
│
├── docs/
├── src/
├── tests/
├── requirements.txt
├── README.md
└── .gitignore
```

## 6. Data Processing
After collecting data from OPW and Met Éireann, the raw observations go through several processing steps to create a structured dataset.

### 6.1 Data Extraction
The system retrieves river water-level observations from the OPW API and rainfall observations from the Met Éireann API. Relevant fields, such as station IDs, timestamps, water levels and rainfall measurements, are extracted.

### 6.2 Station Filtering
The collected observations are filtered to include only the three selected River Shannon monitoring stations and the three selected rainfall stations.

### 6.3 Data Transformation
The extracted data is organised into a consistent structure. Timestamps are converted into a standard format so that observations from both sources can be compared.

### 6.4 Data Validation
The data is checked for missing values, duplicate records and invalid observations to improve data quality before integration.

### 6.5 Data Integration
River water-level observations are combined with rainfall observations using timestamps. For each river observation, the system selects the latest available rainfall observation at or before that time from each selected rainfall station.

### 6.6 Rainfall Feature Calculation
The system calculates rainfall totals over the previous 1-hour, 3-hour and 6-hour periods. These measurements provide additional rainfall information alongside the river water-level observations.

### 6.7 Final Dataset
The processed information is organised into a structured CSV file containing river water-level measurements, rainfall observations and rainfall-related features.

## 7. Database Management

Two databases are used:

**SQLite**
- Local storage of water-level and rainfall records.
- Database creation, loading and verification.

**Supabase PostgreSQL**
- Cloud storage of collected observations.
- Automated data uploads.
- Duplicate protection using unique station IDs and timestamps.
- Record-count verification.

Database credentials are stored in environment variables rather than source code.

## 8. Automation

GitHub Actions automates data collection and Supabase uploads.

| Data source | Frequency |
|---|---|
| OPW | Every 15 minutes |
| Met Éireann | Every 2 hours |

Manual execution is also available through GitHub Actions.

## 9. Final Processed Dataset

File: `data/final_processed_river_dataset.csv`

| Attribute | Result |
|---|---:|
| Total records | 1,338 |
| River stations | 3 |
| Records per station | 446 |
| Columns | 16 |
| Missing values | 0 |
| Duplicate rows | 0 |

The dataset contains observed water levels, rainfall measurements, timestamps, station details and rainfall observation ages.

The project focuses on data acquisition and processing. Predictive modelling and application deployment are outside its current scope.

## 10. Installation and Execution

Install the required libraries:

```bash
pip install -r requirements.txt
```

Run the main scripts:

```bash
python src/opw_acquisition.py
python src/met_acquisition.py
python src/data_integration.py
python src/database_setup.py
python src/database_loading.py
python src/database_verification.py
```

For Supabase, configure the `SUPABASE_DB_URL` environment variable in a `.env` file. Never commit database credentials to GitHub.

## 11. Limitations

- Data availability depends on the source APIs.
- River and rainfall observations may have different timestamps.
- Selected rainfall stations are not confirmed as direct representatives of the river catchments.
- Integrated results depend on the availability and freshness of observations.

## 12. AI Assistance and Attribution

ChatGPT assisted with Python implementation, API integration, data processing, SQL queries, database operations, debugging and workflow configuration.

The student contributed to project requirements, station selection, execution and testing of scripts, review of outputs and verification of stored data.

AI-assisted contributions are identified in the relevant source files. A separate AI prompt-response record is maintained in accordance with module requirements.
CHATGPT :https://chatgpt.com/share/6b25b108-c6b4-83eb-832e-6aa9cc9dddf6 (The original project conversation covered November 10 to December 18, 2026. However, the discussions between November 11 and December 17 became inaccessible in the original chat.I attempted recovery using ChatGPT's Version History and identified Version 6 as containing the required conversation. I then branched it into a new chat to preserve the recovered content.Although the branched conversation is accessible, ChatGPT repeatedly displays "Load the conversation before sharing", preventing the generation of a shareable link.)
## 13. Conclusion

This project demonstrates a complete data engineering workflow for collecting, validating, integrating and storing Irish river water-level and rainfall observations.

The final output is a structured dataset suitable for further environmental data analysis.
