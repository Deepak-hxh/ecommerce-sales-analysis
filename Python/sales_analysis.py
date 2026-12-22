# E-Commerce Sales Analysis
# Python | Pandas | NumPy

import pandas as pd
import numpy as np

# Load dataset
df = pd.read_csv("../dataset/ecommerce_sales_dataset.csv")

# 1. Basic Dataset Information
print("\n--- Dataset Overview ---")
print(df.head())
print("\nDataset Shape:", df.shape)
print("\nMissing Values:\n", df.isnull().sum())

# 2. Data Cleaning
df = df.drop_duplicates()
df["order_date"] = pd.to_datetime(df["order_date"])

df = df.dropna(subset=["sales", "profit"])

# 3. Key Business Metrics
total_sales = df["sales"].sum()
total_profit = df["profit"].sum()
total_orders = df["order_id"].nunique()

profit_margin = np.divide(
    total_profit,
    total_sales,
    out=np.array(0.0),
    where=total_sales != 0
) * 100

print("\n--- Key Performance Indicators ---")
print("Total Sales:", round(total_sales, 2))
print("Total Profit:", round(total_profit, 2))
print("Total Orders:", total_orders)
print("Profit Margin:", round(profit_margin, 2), "%")

# 4. Sales by Region
print("\n--- Regional Sales ---")
regional_sales = df.groupby("region")["sales"].sum()
print(regional_sales.sort_values(ascending=False))

# 5. Top 5 Products
print("\n--- Top 5 Products ---")
top_products = (
    df.groupby("product")["sales"]
    .sum()
    .sort_values(ascending=False)
    .head(5)
)
print(top_products)

# 6. Monthly Sales Trends
print("\n--- Monthly Sales ---")
df["month"] = df["order_date"].dt.to_period("M")
monthly_sales = df.groupby("month")["sales"].sum()
print(monthly_sales)

# 7. Category Performance
print("\n--- Category Performance ---")
category_sales = df.groupby("category").agg(
    total_sales=("sales", "sum"),
    total_profit=("profit", "sum")
)
print(category_sales)

print("\nAnalysis completed successfully!")
