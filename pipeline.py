import json
import requests
import config
import pandas as pd
try:
    response = requests.get(config.API_URL)
    if response.status_code == 200:
        print("connect!")
        data = response.json()
        with open(f"{config.RAW_DATA_DIR}/marketplace_data.json", "w") as file:
            json.dump(data, file, indent=4)
        print("data saved")
        df = pd.read_json(config.RAW_DATA_DIR + "/marketplace_data.json")
        df['rating_rate'] = df['rating'].apply(lambda x: x['rate'])
        df['rating_count'] = df['rating'].apply(lambda x: x['count'])
        df = df.drop(columns=['rating'])
        df['price'] = pd.to_numeric(df['price'], errors='coerce')
        price_mean = df['price'].mean()
        df['price'] = df['price'].fillna(price_mean)
        filtered_df = df[(df['price']>20) & (df['rating_rate']>4)]
        bins = [0,50,150,1000]
        labels = ['Budget', 'Mid-Range', 'Premium']
        filtered_df['Price_Category'] = pd.cut(filtered_df['price'], bins=bins, labels=labels)
        report = filtered_df.groupby('Price_Category').agg({
            'price':'mean',
            'title' :'count'
        }).rename(columns={'title':'product_count'})
        report_path =f"{config.REPORTS_DIR}/profitable_products.csv"
        filtered_df.to_csv(report_path, index=False)
        report_path_excel = f"{config.REPORTS_DIR}/managment_report.xlsx"
        report.to_excel(report_path_excel)
        print("Management report saved as Excel!")
        print("profitable products saved")


    else:
        print("error! your internet connecting but data not available")
except requests.exceptions.RequestException:
    print("error! check your internet connection")
