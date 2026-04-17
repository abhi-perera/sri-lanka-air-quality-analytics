# Sri Lanka Air Quality Analytics

A data analysis and forecasting project focused on **Sri Lanka air quality trends**, using **PM2.5 annual exposure data** and related environmental indicators. This project provides historical analysis, model comparison, future forecasting, and an interactive Streamlit dashboard.

---

## Overview

Air pollution is an important environmental and public health issue. This project was developed to study how Sri Lanka’s air quality has changed over time and to build a practical forecasting workflow using historical national-level environmental data.

The current version of the project focuses on:

- historical PM2.5 analysis
- year-to-year air quality trend analysis
- model comparison
- future PM2.5 forecasting
- interactive dashboard visualization

This repository is designed as both a **portfolio project** and a **foundation for future expansion** into richer datasets, district-level analytics, and more advanced forecasting systems.

---

## Objectives

The main goals of this project are:

- Analyze historical PM2.5 trends in Sri Lanka
- Understand year-to-year changes in air quality
- Build a structured dataset for modeling
- Compare multiple analytical / forecasting approaches
- Generate future PM2.5 forecasts
- Present the findings through a Streamlit dashboard
- Create a clean and expandable project structure for future development

---

## Features

- Historical PM2.5 trend analysis
- Year-to-year PM2.5 change analysis
- Processed dataset generation from raw data
- Model training and comparison workflow
- Forecast generation for future years
- Streamlit dashboard with multiple pages
- Structured codebase for analysis, modeling, and deployment

---

## Dataset

This project currently uses a **Sri Lanka national-level annual environmental dataset**.

### Current dataset characteristics
- Country-level data
- Annual observations
- Environmental indicator values
- PM2.5-related analysis support
- Suitable for historical trend analysis and annual forecasting

### Important note
This dataset is **not**:
- district-level
- hourly
- real-time AQI data
- sensor/station-based air monitoring data

Because of that, this version of the project does **not yet** support:
- district-wise prediction
- next 24-hour district air condition forecasting
- live air quality monitoring
- real-time AQI dashboards

---

## Indicators Used

The project currently works with PM2.5 and selected environmental indicators such as:

- PM2.5 mean annual exposure
- Precipitation
- Forest area percentage
- Greenhouse gas emissions per capita
- Transport-related CO2 emissions
- Renewable electricity percentage
- Renewable energy consumption percentage

These are transformed into a structured dataset used for analysis, modeling, and forecasting.

---

## Project Structure

```text
sri-lanka-air-quality-analytics/
├── .streamlit/
│   └── config.toml
├── assets/
│   └── screenshots/
├── data/
│   ├── raw/
│   │   └── environment_lka.csv
│   └── processed/
├── outputs/
│   ├── figures/
│   ├── reports/
│   └── models/
├── pages/
│   ├── 1_Historical_Analysis.py
│   ├── 2_Model_Results.py
│   ├── 3_Forecast.py
│   └── 4_About.py
├── src/
│   ├── __init__.py
│   ├── analyze_pm25.py
│   ├── build_dataset.py
│   ├── config.py
│   ├── forecast_pm25.py
│   ├── load_data.py
│   ├── train_models.py
│   └── utils.py
├── app.py
├── main.py
├── requirements.txt
└── README.md
```

---

## Methodology

The project follows this workflow:

### 1. Raw data loading
The raw Sri Lanka environmental dataset is loaded from the `data/raw` directory.

### 2. Data transformation
The raw indicator data is reshaped into a modeling-friendly dataset with:
- `Year`
- `pm25`
- selected environmental input features

### 3. Historical analysis
The project generates:
- PM2.5 trend plots
- year-to-year PM2.5 change plots
- descriptive summaries

### 4. Model training and comparison
Different models are trained and evaluated to compare performance on the available data.

### 5. Forecasting
A forecasting approach is used to estimate future PM2.5 values for upcoming years.

### 6. Dashboard presentation
The results are displayed through a Streamlit dashboard with separate pages for:
- historical analysis
- model results
- forecast
- about/project scope

---

## Outputs Generated

Running the project produces files such as:

- processed dataset CSV
- PM2.5 trend image
- PM2.5 change image
- statistical summary report
- model evaluation results
- prediction comparison outputs
- forecast CSV
- saved model files

Typical output locations:

```text
data/processed/
outputs/figures/
outputs/reports/
outputs/models/
```

---

## Screenshots

### Home Dashboard
<img src="assets/screenshots/home-dashboard.png" alt="Home Dashboard" width="900">

### Historical Analysis
<img src="assets/screenshots/historical-analysis.png" alt="Historical Analysis" width="900">

### Model Results
<img src="assets/screenshots/model-results.png" alt="Model Results" width="900">

### Forecast Page
<img src="assets/screenshots/forecast-page.png" alt="Forecast Page" width="900">

---

## Installation

Clone the repository:

```bash
git clone https://github.com/abhi-perera/sri-lanka-air-quality-analytics.git
cd sri-lanka-air-quality-analytics
```

Install the required packages:

```bash
py -m pip install -r requirements.txt
```

---

## How to Run

### Step 1: Run the analysis pipeline

```bash
py main.py
```

This generates the processed dataset, charts, reports, model outputs, and forecast results.

### Step 2: Launch the Streamlit dashboard

```bash
py -m streamlit run app.py
```

---

## Dashboard Pages

The Streamlit dashboard currently includes:

### Home
Provides a quick overview of the project and summary information.

### Historical Analysis
Displays PM2.5 trends, yearly changes, and descriptive statistics.

### Model Results
Shows evaluation metrics and comparison between models.

### Forecast
Displays projected PM2.5 values for future years.

### About
Explains the project scope, limitations, and dataset context.

---

## Technologies Used

- Python
- Pandas
- Matplotlib
- Scikit-learn
- Statsmodels
- Joblib
- Streamlit

---

## Current Limitations

This project currently has the following limitations:

- Uses annual country-level data only
- Does not provide district-level predictions
- Does not provide 24-hour forecasting
- Does not use real-time AQI or sensor data
- Dataset size is limited for advanced modeling
- Forecast results should be treated as exploratory, not operational

---

## Future Improvements

Possible future enhancements include:

- district-level air quality prediction
- 24-hour or short-term forecasting
- real-time AQI integration
- weather API integration
- station/sensor-based modeling
- geospatial district visualizations
- advanced time-series forecasting models
- public cloud deployment

---

## Use Cases

This project can be useful for:

- academic and university projects
- portfolio demonstrations
- environmental data analysis practice
- machine learning workflow demonstrations
- dashboard prototyping
- forecasting system experimentation

---

## Repository Status

This project is currently in the **prototype / research stage**.

It is suitable for learning, demonstration, analysis, and future expansion into a more advanced air quality intelligence platform.

---

## Author

Developed by **Abhi Perera**

GitHub: [abhi-perera](https://github.com/abhi-perera)

---