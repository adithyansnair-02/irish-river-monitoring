# Irish River Water Level Monitoring and Rainfall Data Integration System

## 1. Project Overview

This project collects, processes and integrates river water-level data from the Office of Public Works (OPW) and rainfall data from Met Éireann.

It focuses on three monitoring stations along the River Shannon. The collected data is validated, integrated and stored in SQLite and Supabase PostgreSQL databases.

The project also uses GitHub Actions to automate data collection and database updates.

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

### Met Éireann – Rainfall

API documentation: https://opendata2.met.ie/edr/docs

Selected stations:

| Station | Station ID |
|---|---|
| Gurteen | 15 |
| Mount Dillon | 10 |
| Mullingar | 1 |

Hourly rainfall observations are collected for the latest 48 hours using the `precipitation_amount` parameter. Measurements are in millimetres (mm).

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

The project follows these main stages:

1. **Acquisition:** Collect water-level and rainfall observations through public APIs.
2. **Extraction:** Select relevant stations and required data fields.
3. **Validation:** Check missing values, duplicates and invalid readings.
4. **Integration:** Match rainfall observations with river readings using timestamps.
5. **Transformation:** Calculate rainfall totals over 1-hour, 3-hour and 6-hour periods.
6. **Storage:** Save records in JSON, CSV, SQLite and Supabase.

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

## 13. Conclusion

This project demonstrates a complete data engineering workflow for collecting, validating, integrating and storing Irish river water-level and rainfall observations.

The final output is a structured dataset suitable for further environmental data analysis.
