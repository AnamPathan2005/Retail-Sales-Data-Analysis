import pandas as pd

def clean_data(data):

    # Check missing values
    print("Missing values:")
    print(data.isnull().sum())

    # Remove duplicate records
    data = data.drop_duplicates()

    # Remove rows with missing important values
    data = data.dropna()

    # Convert order date into date format
    data["Order_Date"] = pd.to_datetime(data["Order_Date"])

    # Calculate total sales
    data["Total_Sales"] = data["Quantity"] * data["Unit_Price"]

    return data