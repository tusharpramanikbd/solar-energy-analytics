# Solar Energy Analytics

An individual Python project exploring solar energy potential
and weather patterns in Finland using real-world data.

## About the Project

I developed this project as part of the Python for Systems
Intelligence and Analytics course at the University of Vaasa
in 2026.

The project explores how solar irradiation in Vaasa changes
throughout the year, how weather conditions relate to solar
energy availability, and how historical observations can
be used for short-term solar irradiation prediction.

It also examines national solar electricity generation trends
in Finland and compares Finland's solar PV electricity share
with Belgium.

## Data Sources

The analysis combines data from four different sources.

| Source | Format | Data |
|---|---|---|
| [Open-Meteo](https://open-meteo.com/en/docs/historical-weather-api) | REST API | Historical weather data |
| [NASA POWER](https://power.larc.nasa.gov/) | CSV | Solar irradiation |
| [Statistics Finland](https://stat.fi/en/publication/cm1hs1qfy32tf07w5nzls9o0b) | Excel | National solar electricity statistics |
| [IEA PVPS](https://iea-pvps.org/wp-content/uploads/2025/04/PVPS_Annual_Report_2024_Country_Updates.pdf) | PDF | International photovoltaic benchmarks |

The weather and solar irradiation analysis covers 366 days
in Vaasa during 2024.

The national solar electricity generation trend covers
the period from 2020 to 2024.

Locally stored source files are available in the
[external_data](./external_data) directory.

## Data Pipeline

The project follows a structured data processing workflow:

1. Collect data from the Open-Meteo API and local files.
2. Extract, validate, clean, and transform the data.
3. Store the processed data in MySQL.
4. Retrieve data for statistical and analytical processing.
5. Calculate KPIs and generate analytical results.
6. Export processed data for Power BI.

Separate Python modules handle data collection, database
operations, analytics, and visualisation.

## Analytical Approaches

| Analysis | Purpose |
|---|---|
| Descriptive analytics | Monthly solar irradiation patterns |
| Predictive analytics | One-day-ahead solar irradiation prediction using a 7-day moving average |
| Prescriptive analytics | Seasonal insights to support solar energy planning |
| KPI analysis | Daily solar irradiation, sunshine duration, and cloud cover |
| Trend analysis | Solar electricity generation in Finland from 2020 to 2024 |
| Correlation analysis | Relationship between cloud cover and solar irradiation |
| Benchmarking | Comparison of solar PV electricity shares in Finland and Belgium |

Mean Absolute Error (MAE) was used to evaluate the
moving-average predictions.

## Key Findings

| Metric | Result |
|---|---:|
| Average daily solar irradiation in Vaasa | 2.56 kWh/m²/day |
| Average daily sunshine duration | 7.48 hours |
| Average cloud cover | 67.15% |
| One-day-ahead forecasting MAE | 0.7058 kWh/m²/day |
| Cloud cover and irradiation correlation | -0.4830 |
| Finnish solar electricity generation in 2020 | 218 GWh |
| Finnish solar electricity generation in 2024 | 938 GWh |

Solar irradiation in Vaasa was highest during spring and summer,
with June recording the highest monthly total.

The moving-average forecasting approach captured the general
seasonal pattern but struggled with sudden daily changes.

The correlation analysis showed a moderate negative relationship
between cloud cover and solar irradiation.

## Results and Visualisations

### Monthly Solar Irradiation

![Monthly Solar Irradiation](./charts/descriptive_monthly_solar_irradiation_2024.png)

### Daily Solar Irradiation Prediction

![Daily Solar Irradiation Prediction](./charts/predictive_solar_irradiation_2024.png)

### Additional Results

- [Cloud cover and solar irradiation correlation](./charts/correlation_cloud_cover_solar_irradiation_2024.png)
- [Finland solar electricity generation trend](./charts/trend_finland_solar_generation_2020_2024.png)
- [Finland and Belgium benchmarking](./charts/benchmarking_finland_belgium_pv_share_2024.png)
- [KPI summary](./exports/kpi_summary_2024.xlsx)
- [All generated charts](./charts)

## Power BI Dashboard

A Power BI dashboard was created to present the main findings
and make seasonal weather and solar irradiation patterns
easier to compare.

The dashboard covers:

- Monthly solar irradiation
- Seasonal solar irradiation
- Seasonal sunshine duration
- Monthly average cloud cover

![Power BI Dashboard](./charts/powerbi_dashboard_preview.png)

[View Power BI Dashboard Report](./reports/powerbi_dashboard_solar_report.pdf)

[Power BI Dataset](./exports/powerbi_dashboard_2024.csv)

## Limitations

The local weather and solar irradiation analysis focuses on
one location and one year of data.

The forecasting approach uses a simple moving average rather
than a trained machine learning model. Although it captures
general seasonal patterns, it is less effective at predicting
sudden weather-related changes.

Further analysis across multiple locations and years would
help provide a broader understanding of solar energy potential
in Finland.

## Technologies Used

- Python
- Pandas
- REST API
- MySQL
- SQL
- Matplotlib
- Seaborn
- Power BI
- Conda

## Project Materials

- [Full Project Report](./reports/project_report.pdf)
- [Power BI Dashboard Report](./reports/powerbi_dashboard_solar_report.pdf)
- [Generated Charts](./charts)
- [Analytical Data Exports](./exports)
- [External Data Files](./external_data)

The project report provides a detailed explanation of the
methodology, analytical approaches, results, and limitations.

## Project Setup

### 1. Prerequisites

Make sure the following tools are installed:

- Anaconda or Miniconda
- MySQL Server (version 8.4 recommended)
- A MySQL client, such as MySQL Workbench or Sequel Ace

### 2. Clone the Repository

```bash
git clone https://github.com/tusharpramanikbd/solar-energy-analytics.git
cd solar-energy-analytics
```

### 3. Create and Activate the Conda Environment

```bash
conda env create -f environment.yml
conda activate solar-energy-analytics
```

The required Python dependencies are defined in
`environment.yml`.

### 4. Configure the Database Connection

Start MySQL Server.

Open `src/database.py` and update the database connection
settings inside the `connect_mysql()` function according to
your local MySQL configuration.

Do not commit your personal database credentials.

### 5. Prepare the Database

There are two ways to prepare the database.

#### Option A: Import the Existing Database

Create an empty database:

```sql
CREATE DATABASE IF NOT EXISTS solar_energy_analytics;
```

Import the following SQL file using your MySQL client:

[Database Export](./database/solar_energy_analytics_2026-11-22.sql)

The imported database contains four tables:

- `weather_daily`
- `solar_daily`
- `national_solar`
- `pv_benchmarks`

Note: Import this file into a new or empty database because
it contains DROP TABLE statements.

#### Option B: Build the Database from Source Data

```bash
python main.py
```

This script collects, processes, and stores the data in MySQL.

An internet connection is required to retrieve the
Open-Meteo weather data.

### 6. Run the Analytics

```bash
python run_analytics.py
```

The generated charts and exported files are saved in the
`charts/` and `exports/` directories.

Run all Python commands from the project root directory
with the Conda environment activated.

## Project Structure

| File / Directory | Description |
|---|---|
| `main.py` | Data collection, processing, and database setup |
| `run_analytics.py` | Analytics and output generation |
| `src/` | Python modules |
| `external_data/` | Original external data files |
| `database/` | MySQL database export |
| `charts/` | Generated visualisations |
| `exports/` | CSV and Excel outputs |
| `reports/` | Project report and exported Power BI dashboard |
| `environment.yml` | Conda environment configuration |