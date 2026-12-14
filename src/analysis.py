
def monthly_sales(data):

    # Group sales by month
    monthly = data.groupby(data["Order_Date"].dt.month)["Total_Sales"].sum()

    return monthly


def product_sales(data):

    # Calculate sales for each product
    products = data.groupby("Product")["Total_Sales"].sum()

    return products


def region_sales(data):

    # Calculate sales for each region
    regions = data.groupby("Region")["Total_Sales"].sum()

    return regions
