# Lahore Environmental Monitor - Data Pipeline

An end-to-end data pipeline that collects, processes, stores and visualizes weather and air quality data for Lahore, Pakistan.

The pipeline combines historical and daily environmental data to provide insights into temperature, humidity, precipitation, wind speed, and air pollution levels through an interactive Power BI dashboard.

## Project Overview

The project demonstrates how a modern data stack can be used to build an automated environmental monitoring platform.

It integrates external APIs, Python-based data ingestion, AWS cloud storage, Snowflake data warehousing, dbt transformations, Apache Airflow orchestration and Power BI visualization.

## Architecture

```text
       Open-Meteo APIs
              |
              v
     Python Data Ingestion
              |
       Data Validation
              |
              v
          AWS S3
        (Raw Storage)
              |
              v
          Snowflake
        (Bronze Layer)
              |
       Combined Views
              |
              v
          Power BI
       (Visualization)

       Apache Airflow
       (Orchestration)
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data extraction and ingestion |
| Open-Meteo API | Weather and air quality data |
| AWS S3 | Cloud-based raw data storage |
| AWS IAM | Access management |
| Snowflake | Cloud data warehouse |
| dbt | Data transformation and testing |
| Apache Airflow | Workflow orchestration |
| Docker | Airflow environment |
| Power BI | Dashboard development |
| Git & GitHub | Version control |

## Data Sources

The project uses the following Open-Meteo APIs:

**1. Weather API**
- Temperature
- Relative humidity
- Apparent temperature
- Precipitation
- Wind speed
- Surface pressure

**2. Air Quality API**
- PM2.5
- PM10
- Carbon monoxide
- Nitrogen dioxide
- Sulphur dioxide
- Ozone
- US Air Quality Index
- European Air Quality Index

Location: Lahore, Pakistan

Coordinates:
- Latitude: 31.5204
- Longitude: 74.3587

Historical data covers September 24, 2026, through December 24, 2026, at hourly intervals.

Daily ingestion collects updated environmental data.

**Data quality note:** Open-Meteo environmental data is model-based. It should not be interpreted as direct measurements from Lahore's ground-based monitoring stations.

## Pipeline Components

### 1. Data Ingestion

Python scripts retrieve weather and air quality information from Open-Meteo APIs.

The ingestion process includes:
- API requests
- Retry handling
- Data validation
- Logging
- Local JSON storage
- AWS S3 uploads

### 2. Historical Data Collection

Separate Python scripts retrieve historical weather and air quality datasets.

The historical datasets contain 2,208 hourly records each, covering 92 days.

Data is stored in CSV format and uploaded to AWS S3.

### 3. AWS S3 Storage

AWS S3 serves as the raw data storage layer.

The bucket uses date-partitioned paths for daily ingestion.

Example:

```text
city-environment-riffa/
|
├── raw/
│   ├── weather/
│   ├── air_quality/
│   └── historical/
│       ├── weather/
│       └── air_quality/
```

### 4. Snowflake Data Warehouse

Snowflake stores the ingested environmental data.

Database:

`CITY_ENVIRONMENT_DB`

Schemas:

- BRONZE
- STAGING
- MARTS

Historical datasets are loaded into dedicated tables:

- WEATHER_HISTORICAL_RAW
- AIR_QUALITY_HISTORICAL_RAW

Daily JSON datasets are loaded into:

- WEATHER_RAW
- AIR_QUALITY_RAW

Combined views provide a unified dataset for Power BI:

- WEATHER_COMBINED
- AIR_QUALITY_COMBINED

### 5. Data Transformation with dbt

dbt is used to transform raw environmental data into structured analytical models.

The project includes:
- Staging models
- Source definitions
- Schema tests
- Data quality checks

### 6. Workflow Orchestration with Apache Airflow

Apache Airflow orchestrates the daily pipeline.

The workflow consists of:

1. Run Python ingestion.
2. Load raw data into Snowflake.
3. Execute dbt models.
4. Run dbt tests.

Airflow runs in a Docker-based environment.

The scheduled workflow is configured for daily execution.

### 7. Power BI Dashboard

Power BI connects directly to the combined Snowflake views.

The single-page dashboard provides an overview of Lahore's environmental conditions.

**Key Performance Indicators:**
- Average Temperature
- Average Humidity
- Average Wind Speed
- Average PM2.5
- Average PM10
- Average US AQI

**Trend Analysis:**
- Temperature Variation Over Time
- Air Quality Index (AQI) Variation
- Relative Humidity Variation
- Fine Particulate Matter (PM2.5) Concentration

## Repository Structure

```text
city-environmental-intelligence/
|
├── ingestion/
│   ├── weather.py
│   ├── air_quality.py
│   ├── storage.py
│   ├── s3_storage.py
│   ├── validation.py
│   ├── logger.py
│   ├── historical_weather.py
│   ├── historical_air_quality.py
│   └── upload_historical.py
|
├── data/
│   └── historical/
|
├── city_environment_dbt/
│   ├── models/
│   └── dbt_project.yml
|
├── airflow/
│   ├── dags/
│   │   └── city_environment_pipeline.py
│   └── docker-compose.yaml
|
├── main.py
├── requirements.txt
└── README.md
```

## Running the Project

### 1. Clone the Repository

```bash
git clone https://github.com/riffansari/city-environmental-intelligence.git

cd city-environmental-intelligence
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure AWS Credentials

Configure AWS credentials using the AWS CLI or environment variables.

Ensure the IAM permissions allow access to the project S3 bucket.

### 5. Run Data Ingestion

```bash
python main.py
```

### 6. Run dbt

Navigate to the dbt project directory:

```bash
cd city_environment_dbt
```

Configure your Snowflake connection in the dbt profiles file.

Execute:

```bash
dbt debug
dbt run
dbt test
```

### 7. Run Airflow

Navigate to the Airflow directory:

```bash
cd airflow
```

Start the Docker environment:

```bash
docker compose up -d
```

Access the Airflow web interface and enable the project DAG.

## Future Improvements

- Add additional environmental indicators.
- Implement incremental data loading.
- Improve historical data management.
- Add automated Power BI refresh.
- Introduce additional data quality checks.
- Expand monitoring to multiple cities.

## Project Objective

The objective of this project is to demonstrate practical implementation of an end-to-end data pipeline using cloud infrastructure, data warehousing, transformation, orchestration, and business intelligence tools.

It combines data engineering and analytics concepts into a single practical application.
