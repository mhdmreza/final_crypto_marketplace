import os
API_URL = "https://fakestoreapi.com/products"
RAW_DATA_DIR = "raw_data"
REPORTS_DIR = "reports"
os.makedirs(RAW_DATA_DIR, exist_ok=True)
os.makedirs(REPORTS_DIR, exist_ok=True)
print("files created✅")