# 📊 Automated Marketplace Data Pipeline & Analytics

A production-ready Python data pipeline that automates the process of extracting, cleaning, and analyzing product data from a marketplace API, delivering business-ready insights directly to management.

## 🚀 Key Features
* **Automated Data Ingestion:** Fetches raw data from the marketplace API and stores it locally as JSON.
* **Data Transformation & Cleaning:** Normalizes nested structures (like ratings), handles missing prices using mean imputation, and filters high-value products.
* **Multi-Layered Aggregation:** Segments products into price categories (`Budget`, `Mid-Range`, `Premium`) using Pandas `pd.cut`.
* **Business Intelligence Reporting:** Generates an automated, executive-ready Excel report (`management_report.xlsx`) utilizing `groupby` and multi-column aggregation.

## 📁 Project Structure
└── final_crypto_marketplace/
├── raw_data/
│   └── marketplace_data.json
├── reports/
│   ├── profitable_products.csv
│   └── management_report.xlsx
├── config.py
├── pipeline.py
└── README.md
## 🛠️ Installation & How to Run

Follow these simple steps to get the pipeline running on your local machine:

### Step 1: Install Dependencies
Open your terminal and run the following command to install all the required libraries:
```bash
pip install requests pandas openpyxl