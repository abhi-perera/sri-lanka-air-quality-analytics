# Sri Lanka Air Quality Analytics

A Streamlit-based data analytics and forecasting project for Sri Lanka air quality trends, focused on PM2.5 historical analysis and annual forecasting.

## Features
- Historical PM2.5 trend analysis
- Year-to-year PM2.5 change analysis
- Model comparison
- Forecast visualization
- Streamlit dashboard

## Tech Stack
- Python
- Pandas
- Scikit-learn
- Statsmodels
- Streamlit
- Matplotlib

## Project Structure
- `src/` - data processing, analysis, training, forecasting
- `pages/` - Streamlit multi-page dashboard
- `data/raw/` - raw dataset
- `data/processed/` - processed dataset
- `outputs/` - generated charts, reports, and model results

## Run locally
```bash
py main.py
py -m streamlit run app.py