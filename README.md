
# 📝 Retail Sales Dashboard Project

## Overview

This project processes the Online Retail II dataset to provide sales insights through an automated ETL pipeline, data analysis, visualization, and reporting.

## Folder Structure

sales_dashboard_project/
├── data/
│ └── online_retail_II.csv # Raw dataset (download from UCI)
├── output/
│ ├── cleaned_online_retail_II.csv # Cleaned data
│ ├── category_sales.csv # Sales by product
│ ├── country_sales.csv # Sales by country
│ ├── monthly_sales.csv # Sales by month
│ ├── daily_sales_with_ma.csv # Daily sales + moving average
│ ├── sales_trend.png # Chart: sales trend
│ ├── top_categories.png # Chart: top product categories
│ ├── top_countries.png # Chart: top countries
│ └── Sales_Report.pdf # PDF report
├── load_and_prepare_data.py # Data cleaning script
├── sales_analysis.py # Aggregation and analysis
├── generate_report.py # Charts and PDF report generation
├── data_refresh.py # Automated daily pipeline runner
├── requirements.txt # Python dependencies
└── README.md # Project documentation


## Setup

1. Clone the repo and navigate to the project folder.

2. Download the Online Retail II dataset CSV from [UCI ML Repository](https://archive.ics.uci.edu/ml/datasets/online+retail+ii) and place it as `data/online_retail_II.csv`.

3. Create a Python virtual environment (recommended):

```bash
python -m venv venv
source venv/bin/activate  # Linux/macOS
venv\Scripts\activate     # Windows

    Install dependencies:

pip install -r requirements.txt

Usage
One-time Run (manual execution of the pipeline):

Run each step in sequence:

python load_and_prepare_data.py
python sales_analysis.py
python generate_report.py

This will generate cleaned data, aggregated CSVs, charts, and a PDF report under the output/ folder.
Automated Daily Run

Start the scheduler that will run the pipeline every day at 2:00 AM:

python data_refresh.py

Leave this running to automate daily data processing and reporting.
Notes

    Ensure the output/ folder exists before running scripts, or create it manually.

    Modify scheduled time in data_refresh.py if needed.

    You can enhance the project with more visualizations or dashboarding tools like Power BI or Tableau.