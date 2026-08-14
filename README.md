# Weather Data Platform

End-to-end data engineering platform for extracting, validating, transforming, storing, orchestrating, and analyzing weather data from multiple Bolivian cities.

The project implements a complete data pipeline using Python, PostgreSQL, Docker, Apache Airflow, and SQL-based analytical layers.

---

## Project Overview

The Weather Data Platform is an end-to-end Data Engineering project designed to demonstrate the construction of a production-oriented data pipeline.

The platform extracts hourly weather data for nine Bolivian cities, validates the incoming data against a defined data contract, transforms the data into a structured Silver layer, loads it into PostgreSQL, generates aggregated Gold data, and exposes analytical views for reporting and analysis.

The complete pipeline is orchestrated with Apache Airflow and executed inside Docker containers.

### Cities Processed

The pipeline currently processes weather data for:

- Cobija
- Cochabamba
- La Paz
- Oruro
- Potosí
- Santa Cruz
- Sucre
- Tarija
- Trinidad

### Pipeline Flow

```text
Weather API
     │
     ▼
   Extract
     │
     ▼
   Validate
     │
     ▼
  Transform
     │
     ▼
    Silver
     │
     ▼
 PostgreSQL
     │
     ▼
    Gold
     │
     ▼
  Analytics
     │
     ▼
Analytical Views
```

## Architecture

The platform follows a layered data engineering architecture.

### 1. Extraction Layer

Weather data is extracted from the Open-Meteo API for multiple Bolivian cities.

The extraction process:

- Requests hourly weather data.
- Processes multiple cities.
- Stores raw API responses.
- Uses Python and the requests library.
- Includes logging and error handling.

### 2. Validation Layer

Incoming data is validated before being processed further.

The validation layer uses a defined data contract to verify:

- Required fields.
- Data structure.
- Expected weather attributes.
- Data types.
- Presence of hourly data.
- Required metadata.

Invalid data is rejected before entering the transformation layer.

### 3. Silver Layer

Validated weather data is transformed into a structured analytical format.

The Silver layer is stored as a Parquet dataset and contains structured hourly weather records.

Main attributes include:

- City
- Timestamp
- Temperature
- Humidity
- Precipitation
- Pressure
- Cloud cover
- Wind speed

### 4. PostgreSQL Layer

The transformed data is loaded into PostgreSQL.

PostgreSQL acts as the central analytical database for the platform.

The database contains:

- Operational weather data.
- Gold-level aggregated data.
- Analytical views.
- Pipeline execution metadata.
- Data quality information.

### 5. Gold Layer

The Gold layer contains business-oriented aggregated metrics.

The main Gold table is:

`gold.city_weather_summary`

It contains aggregated metrics by city:

- Average temperature.
- Minimum temperature.
- Maximum temperature.
- Average humidity.
- Total precipitation.
- Last update timestamp.

Example:

```text
city          avg_temperature   min_temperature   max_temperature
------------------------------------------------------------------
Cobija              27.23            21.00             34.20
Trinidad            27.06            22.10             33.70
Santa Cruz          23.61            15.60             29.00
Cochabamba          17.19             9.00             28.80
```

### 6. Analytics Layer

The Analytics layer provides business-oriented views on top of the Gold layer.

Current analytical views include:

- `analytics.city_temperature_ranking`
- `analytics.city_precipitation_ranking`
- `analytics.city_weather_classification`

These views provide analytical insights such as:

- Temperature ranking by city.
- Precipitation ranking.
- Weather profile classification.
- Average temperature.
- Average humidity.
- Total precipitation.

Example weather profiles include:

- Hot & Dry
- Hot & Wet
- Moderate
- Cold

### 7. Orchestration Layer

Apache Airflow orchestrates the complete pipeline.

The DAG is:

```text
extract_weather
       │
       ▼
transform_weather
       │
       ▼
create_database
       │
       ▼
load_postgres
       │
       ▼
check_data_quality
       │
       ▼
build_gold_layer
       │
       ▼
analytics
```

The pipeline is configured with:

- Automatic retries.
- Retry delays.
- Execution timeouts.
- Daily scheduling.
- Dependency management.
- Data quality checks.

## Data Quality

Data quality is treated as an explicit stage of the pipeline rather than an implicit assumption.

The platform validates data before loading it into PostgreSQL.

The data quality layer verifies:

- Total record count.
- Number of processed cities.
- Timestamp ranges.
- Null temperatures.
- Null humidity values.
- Null precipitation values.

Example validation result:

```text
total_records      | 1512
total_cities       | 9
min_timestamp      | 2026-08-03 00:00:00
max_timestamp      | 2026-08-09 23:00:00
null_temperatures  | 0
null_humidity      | 0
null_precipitation | 0
```

## Pipeline Monitoring

The platform also records pipeline execution metadata.

Example execution record:

```text
pipeline_name   | weather_pipeline
status          | SUCCESS
records_loaded  | 1512
cities_processed| 9
```

This provides visibility into pipeline execution and allows future monitoring and observability improvements.

## Tech Stack

### Programming

- Python 3
- SQL

### Data Processing

- Pandas
- PyArrow
- Requests

### Database

- PostgreSQL 17
- psycopg2

### Orchestration

- Apache Airflow 2.10.5

### Infrastructure

- Docker
- Docker Compose

### Data Formats

- JSON
- Parquet

### Development Tools

- Git
- GitHub
- Ruff

## Project Structure

```text
weather-data-platform/
│
├── airflow/
│   └── dags/
│       └── weather_pipeline.py
│
├── data/
│   ├── raw/
│   ├── validated/
│   └── silver/
│
├── docs/
│   ├── api_contract.md
│   ├── architecture.md
│   └── data_dictionary.md
│
├── reports/
│   └── validation_report.json
│
├── src/
│   │
│   ├── config/
│   │   └── cities.py
│   │
│   ├── database/
│   │   ├── config.py
│   │   ├── connection.py
│   │   ├── manager.py
│   │   └── repository.py
│   │
│   ├── extract/
│   │   ├── extract_weather.py
│   │   └── weather_client.py
│   │
│   ├── load/
│   │
│   ├── pipeline/
│   │   └── pipeline.py
│   │
│   ├── tasks/
│   │   ├── extract_task.py
│   │   ├── transform_task.py
│   │   ├── database_task.py
│   │   ├── load_task.py
│   │   ├── data_quality_task.py
│   │   ├── gold_task.py
│   │   └── analytics_task.py
│   │
│   ├── transform/
│   │   ├── silver_writer.py
│   │   ├── transform_runner.py
│   │   └── weather_transformer.py
│   │
│   ├── validation/
│   │   ├── data_quality_validator.py
│   │   ├── validation_runner.py
│   │   └── weather_validator.py
│   │
│   └── utils/
│       ├── exceptions.py
│       ├── file_manager.py
│       └── logger.py
│
├── Dockerfile
├── Dockerfile.airflow
├── docker-compose.yml
├── requirements.txt
├── requirements-airflow.txt
├── pyproject.toml
└── README.md
```

## Data Source

The platform uses the Open-Meteo API as its weather data source.

The API provides hourly weather information that is extracted and processed by the pipeline.

The project currently collects data for nine Bolivian cities.

The API contract and expected data structure are documented in:

`docs/api_contract.md`

## Database Model

The PostgreSQL database follows a layered approach.

### Source / Operational Data

`weather_data`

Contains the transformed hourly weather records loaded from the Silver layer.

### Gold Layer

`gold.city_weather_summary`

Contains aggregated weather metrics by city.

### Analytics Layer

- `analytics.city_temperature_ranking`
- `analytics.city_precipitation_ranking`
- `analytics.city_weather_classification`

These views expose analytical metrics for reporting and future visualization.

## Installation

### Prerequisites

The project requires:

- Docker
- Docker Compose
- Git
- Python 3

### Clone the repository

```bash
git clone https://github.com/willamsburgoa-hash/weather-data-platform.git
cd weather-data-platform
```

### Configure environment variables

Create the required environment files according to the project configuration.

The project uses environment variables for database and Airflow configuration.

### Start the platform

```bash
docker compose up -d --build
```

### Check running containers

```bash
docker ps
```

The main services include:

- weather-postgres
- weather-pipeline
- airflow-webserver
- airflow-scheduler

### Access Airflow

Open:

`http://localhost:8080`

Airflow is used to monitor and manually trigger the `weather_pipeline` DAG.

## Running the Pipeline

The main Airflow DAG is:

`weather_pipeline`

The pipeline executes the following tasks:

```text
extract_weather
        ↓
transform_weather
        ↓
create_database
        ↓
load_postgres
        ↓
check_data_quality
        ↓
build_gold_layer
        ↓
analytics
```

The pipeline can be triggered manually from the Airflow interface.

The DAG is also configured for daily execution.

## Analytical Results

The Analytics layer allows the platform to answer questions such as:

### Which city has the highest average temperature?

```text
Cobija       27.23°C
Trinidad     27.06°C
Santa Cruz   23.61°C
```

### Which city has the highest precipitation?

```text
Santa Cruz   28.70
Trinidad     14.60
Cobija        1.00
```

### How are cities classified?

The analytical classification produces profiles such as:

```text
Cobija        → Hot & Dry
Trinidad      → Hot & Wet
Santa Cruz    → Moderate
Cochabamba    → Moderate
Tarija        → Moderate
Sucre         → Moderate
La Paz        → Cold
Potosí        → Cold
Oruro         → Cold
```

## Roadmap

### Completed

- [x] Project structure
- [x] Weather API integration
- [x] Multi-city extraction
- [x] Data contract
- [x] Data validation
- [x] Silver layer
- [x] PostgreSQL integration
- [x] Docker containerization
- [x] Apache Airflow orchestration
- [x] Data quality checks
- [x] Gold layer
- [x] Analytics layer
- [x] Analytical views
- [x] Pipeline execution tracking
- [x] Automated retries
- [x] Execution timeout configuration

### Next

- [ ] Add automated tests
- [ ] Add more comprehensive data quality checks
- [ ] Add pipeline monitoring and alerting
- [ ] Add dashboard visualization
- [ ] Add historical data analysis
- [ ] Improve observability
- [ ] Add CI/CD with GitHub Actions

## Future Improvements

The project can be extended toward a more production-oriented architecture.

Potential improvements include:

### Data Orchestration

- Implement more granular Airflow DAGs.
- Add sensors and scheduling improvements.
- Add failure notifications.
- Add task-level monitoring.

### Data Quality

- Add Great Expectations or equivalent validation tooling.
- Implement freshness checks.
- Add anomaly detection.
- Validate data distributions.

### Data Storage

- Introduce object storage such as Amazon S3 or MinIO.
- Separate raw, Silver, and Gold storage more explicitly.
- Partition historical datasets by date.

### Analytics

- Add additional analytical views.
- Add historical trend analysis.
- Compare cities over time.
- Detect unusual weather patterns.

### Visualization

The analytical layer can be connected to a BI tool such as:

- Apache Superset
- Metabase
- Grafana

This would allow the platform to expose dashboards based on the PostgreSQL Analytics layer.

### CI/CD

Future versions could include:

- Automated linting.
- Automated tests.
- Docker image validation.
- DAG validation.
- GitHub Actions.
- Automated deployment.

## Engineering Practices Demonstrated

This project demonstrates several core Data Engineering concepts:

- ETL pipeline design.
- Layered data architecture.
- Data contracts.
- Data validation.
- Data quality.
- Batch processing.
- PostgreSQL data modeling.
- SQL analytical transformations.
- Window functions.
- Aggregations.
- Docker containerization.
- Workflow orchestration.
- Pipeline retries.
- Execution timeouts.
- Logging.
- Error handling.
- Git version control.
- Analytical data modeling.

## Project Status

**Status:** Completed MVP / Portfolio Project

The current implementation demonstrates an end-to-end weather data platform capable of extracting, validating, transforming, loading, orchestrating, aggregating, and analyzing weather data.

The architecture is intentionally designed so additional production-oriented capabilities can be added without changing the fundamental pipeline structure.

## Author

**Willams Burgoa**

Data Engineering portfolio project focused on:

- Python
- SQL
- PostgreSQL
- Apache Airflow
- Docker
- Data Quality
- ETL / ELT
- Data Architecture