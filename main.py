
import pandas as pd

from src.data_cleaning import clean_data
from src.analysis import monthly_sales, product_sales, region_sales

# Load dataset
data = pd.read_csv("data/sales_data.csv")

# Clean dataset
data = clean_data(data)

# Total revenue
print("\nTOTAL REVENUE:")
print(data["Total_Sales"].sum())

# Category-wise sales
print("\nCATEGORY-WISE SALES:")
print(data.groupby("Category")["Total_Sales"].sum())

# Monthly sales
print("\nMONTHLY SALES:")
print(monthly_sales(data))

# Product-wise sales
print("\nPRODUCT-WISE SALES:")
print(product_sales(data))

# Region-wise sales
print("\nREGION-WISE SALES:")
print(region_sales(data))
