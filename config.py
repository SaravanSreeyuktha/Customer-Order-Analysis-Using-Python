# ==========================================
# CUSTOMER ORDER ANALYSIS - CONFIGURATION
# ==========================================

# OPTION 1: LOCAL DATASET
# Example: "data/raw/online_retail_II.xlsx"

# OPTION 2: ONLINE DATASET
# Example: "https://example.com/orders.csv"

DATA_SOURCE = "data/raw/online_retail_II.xlsx"

SHEET_NAME = None

COLUMN_MAPPING = {
    # "Invoice": "Order_ID",
    # "StockCode": "Product_ID",
    # "Description": "Product_Name",
    # "Quantity": "Quantity",
    # "Price": "Unit_Price",
    # "Customer ID": "Customer_ID",
    # "Country": "Country"
}

# Output configuration
OUTPUT_FOLDER = "output"
CHART_FOLDER = "charts"

# Number of products/customers to display
TOP_N = 10
