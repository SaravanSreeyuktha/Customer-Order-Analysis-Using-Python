import pandas as pd
import os

from data_loader import load_dataset
from dataset_selector import select_dataset_source

print("\nCUSTOMER ORDER ANALYSIS PROJECT")

# Select dataset
dataset_source = select_dataset_source()

# Load selected dataset
df = load_dataset(dataset_source)

print("\nFIRST FIVE RECORDS:")
print(df.head())

print("\nDATASET SHAPE:")
print(df.shape)

print("\nCOLUMN NAMES:")
print(df.columns.tolist())

print("\nDATASET INFORMATION:")
df.info()

print("\nMISSING VALUES:")
print(df.isnull().sum())

print("\nDATASET LOADED SUCCESSFULLY!")

# ==========================================
# DATA CLEANING
# ==========================================

print("\n========== DATA CLEANING ==========")

print("\nMissing values before cleaning:")
print(df.isnull().sum())

duplicates = df.duplicated().sum()
print("\nDuplicate records:", duplicates)

cancelled_orders = df[
    df["Invoice"].astype(str).str.startswith("C")
]
print("Cancelled invoice records:", len(cancelled_orders))

returned_items = df[df["Quantity"] < 0]
print("Returned item records:", len(returned_items))

clean_df = df.copy()
clean_df = clean_df.dropna(subset=["Customer ID"])
clean_df = clean_df.dropna(subset=["Description"])
clean_df = clean_df.drop_duplicates()
clean_df = clean_df[
    ~clean_df["Invoice"].astype(str).str.startswith("C")
]
clean_df = clean_df[clean_df["Quantity"] > 0]
clean_df = clean_df[clean_df["Price"] > 0]
clean_df["Description"] = (
    clean_df["Description"].str.strip()
)
clean_df["TotalAmount"] = (
    clean_df["Quantity"] * clean_df["Price"]
)

print("\n========== CLEANED DATASET ==========")
print("Original records:", len(df))
print("Cleaned records:", len(clean_df))

print("\nRemaining missing values:")
print(clean_df.isnull().sum())
print("\nCleaned dataset preview:")
print(clean_df.head())

import os
os.makedirs("output", exist_ok=True)
clean_df.to_csv(
    "output/cleaned_orders.csv",
    index=False
)
print("\nCleaned dataset saved successfully!")

# ==========================================
# CUSTOMER CLASSIFICATION
# ==========================================

print("\n========== CUSTOMER ANALYSIS ==========")
customer_summary = clean_df.groupby("Customer ID").agg(
    Total_Spending=("TotalAmount", "sum"),
    Total_Orders=("Invoice", "nunique"),
    Total_Quantity=("Quantity", "sum")
)
customer_summary["Average_Order_Value"] = (
    customer_summary["Total_Spending"] /
    customer_summary["Total_Orders"]
)

# ------------------------------------------
# PYTHON DATA STRUCTURES
# ------------------------------------------

customer_list = customer_summary.index.tolist()
top_10_customers = tuple(
    customer_summary.sort_values(
        "Total_Spending",
        ascending=False
    ).head(10).itertuples()
)
customer_spending = (
    customer_summary["Total_Spending"].to_dict()
)
unique_customers = set(customer_list)
print("Total unique customers:", len(unique_customers))

# ------------------------------------------
# CUSTOMER CLASSIFICATION
# ------------------------------------------

low_threshold = customer_summary["Total_Spending"].quantile(0.33)
high_threshold = customer_summary["Total_Spending"].quantile(0.67)
customer_classification = {
    "Low Value": [],
    "Medium Value": [],
    "High Value": []
}
for customer_id, spending in customer_spending.items():
    if spending <= low_threshold:
        customer_classification["Low Value"].append(customer_id)
    elif spending <= high_threshold:
        customer_classification["Medium Value"].append(customer_id)
    else:
        customer_classification["High Value"].append(customer_id)

# ------------------------------------------
# DISPLAY RESULTS
# ------------------------------------------

print("\nCUSTOMER CLASSIFICATION:")
for category, customers in customer_classification.items():
    print(category, ":", len(customers), "customers")
print("\nLOW VALUE THRESHOLD: £", round(low_threshold, 2))
print("HIGH VALUE THRESHOLD: £", round(high_threshold, 2))
print("\nTOP 10 CUSTOMERS:")
for customer in top_10_customers:
    print(
        "Customer ID:", customer.Index,
        "| Spending: £", round(customer.Total_Spending, 2),
        "| Orders:", customer.Total_Orders
    )
print("\nCUSTOMER ANALYSIS COMPLETED!")

# ------------------------------------------
# SAVE CUSTOMER REPORT
# ------------------------------------------


# Correctly map each customer to their category

customer_category_map = {}

for category, customers in customer_classification.items():
    for customer_id in customers:
        customer_category_map[customer_id] = category

customer_summary["Customer_Category"] = (
    customer_summary.index.map(customer_category_map)
)
customer_summary.to_csv(
    "output/customer_analysis.csv"
)
print("\nCustomer analysis saved successfully!")

# ==========================================
# PRODUCT AND CATEGORY ANALYSIS
# ==========================================

print("\n========== PRODUCT ANALYSIS ==========")
# ------------------------------------------
# 1. PRODUCT POPULARITY
# ------------------------------------------
product_summary = clean_df.groupby(
    ["StockCode", "Description"]
).agg(
    Total_Quantity=("Quantity", "sum"),
    Total_Revenue=("TotalAmount", "sum"),
    Number_of_Invoices=("Invoice", "nunique")
).reset_index()
top_products = product_summary.sort_values(
    by="Total_Quantity",
    ascending=False
).head(10)
print("\nTOP 10 MOST POPULAR PRODUCTS:")
print(top_products.to_string(index=False))
top_revenue_products = product_summary.sort_values(
    by="Total_Revenue",
    ascending=False
).head(10)
print("\nTOP 10 PRODUCTS BY REVENUE:")
print(top_revenue_products.to_string(index=False))
# ------------------------------------------
# 2. PRODUCT CATEGORY CLASSIFICATION
# ------------------------------------------
def classify_category(description):
    description = str(description).upper()
    if any(word in description for word in [
        "LIGHT", "LAMP", "BULB", "LED"
    ]):
        return "Lighting"
    elif any(word in description for word in [
        "BAG", "PURSE", "WALLET", "SCARF",
        "HAT", "SHOES", "CLOTHING"
    ]):
        return "Fashion and Accessories"
    elif any(word in description for word in [
        "MUG", "CUP", "PLATE", "BOWL",
        "KITCHEN", "COOK", "TEA", "GLASS"
    ]):
        return "Kitchen and Dining"
    elif any(word in description for word in [
        "CHRISTMAS", "CARD", "WRAPPING",
        "GIFT", "ORNAMENT"
    ]):
        return "Gifts and Decorations"
    elif any(word in description for word in [
        "TOY", "DOLL", "GAME", "PUZZLE"
    ]):
        return "Toys and Games"
    elif any(word in description for word in [
        "BOX", "BASKET", "STORAGE",
        "HOLDER", "HOOK"
    ]):
        return "Storage and Household"
    else:
        return "Other"
clean_df["Category"] = clean_df[
    "Description"
].apply(classify_category)

# INVESTIGATE OTHER CATEGORY

other_products = clean_df[
    clean_df["Category"] == "Other"
]
other_summary = other_products.groupby(
    "Description"
).agg(
    Total_Quantity=("Quantity", "sum"),
    Total_Revenue=("TotalAmount", "sum")
).sort_values(
    by="Total_Revenue",
    ascending=False
)

print("\nTOP 20 PRODUCTS IN OTHER CATEGORY:")
print(other_summary.head(20).to_string())

other_revenue = other_products["TotalAmount"].sum()

print("\nOther category revenue: £", round(other_revenue, 2))

print(
    "Other category revenue percentage:",
    round(other_revenue / clean_df["TotalAmount"].sum() * 100, 2),
    "%"
)

# ------------------------------------------
# 3. CATEGORY REVENUE ANALYSIS
# ------------------------------------------
category_summary = clean_df.groupby(
    "Category"
).agg(
    Total_Quantity=("Quantity", "sum"),
    Total_Revenue=("TotalAmount", "sum"),
    Unique_Products=("StockCode", "nunique")
).reset_index()
category_summary = category_summary.sort_values(
    by="Total_Revenue",
    ascending=False
)
print("\nCATEGORY PERFORMANCE:")
print(category_summary.to_string(index=False))
# ------------------------------------------
# 4. COUNTRY-WISE SALES ANALYSIS
# ------------------------------------------
country_summary = clean_df.groupby("Country").agg(
    Total_Revenue=("TotalAmount", "sum"),
    Total_Quantity=("Quantity", "sum"),
    Unique_Customers=("Customer ID", "nunique")
).sort_values(
    by="Total_Revenue",
    ascending=False
)
print("\nTOP 10 COUNTRIES BY REVENUE:")
print(country_summary.head(10).to_string())
# ------------------------------------------
# 5. BUSINESS METRICS
# ------------------------------------------
total_revenue = clean_df["TotalAmount"].sum()
total_quantity = clean_df["Quantity"].sum()
total_invoices = clean_df["Invoice"].nunique()
print("\n========== BUSINESS METRICS ==========")
print("Total Revenue: £", round(total_revenue, 2))
print("Total Products Sold:", total_quantity)
print("Total Invoices:", total_invoices)
print(
    "Average Invoice Value: £",
    round(total_revenue / total_invoices, 2)
)
best_category = category_summary.iloc[0]
print("\nMOST REVENUE-GENERATING CATEGORY:")
print(best_category["Category"])
# ------------------------------------------
# 6. SAVE ANALYSIS RESULTS
# ------------------------------------------
top_products.to_csv(
    "output/top_products.csv",
    index=False
)
top_revenue_products.to_csv(
    "output/top_revenue_products.csv",
    index=False
)
category_summary.to_csv(
    "output/category_analysis.csv",
    index=False
)
country_summary.to_csv(
    "output/country_analysis.csv"
)
print("\nPRODUCT ANALYSIS COMPLETED!")
print("All analysis files saved successfully!")


# ==========================================
# STEP 7: PROFESSIONAL SALES DASHBOARD
# ==========================================

import matplotlib.pyplot as plt
import os

os.makedirs("charts", exist_ok=True)

# Prepare customer classification
customer_counts = (
    customer_summary["Customer_Category"]
    .value_counts()
    .reindex(
        ["Low Value", "Medium Value", "High Value"],
        fill_value=0
    )
)

# Top 10 customers by spending
top_customers = customer_summary.sort_values(
    by="Total_Spending",
    ascending=False
).head(10)

# Create 4-chart dashboard
fig, axes = plt.subplots(
    2, 2,
    figsize=(20, 14)
)

fig.suptitle(
    "CUSTOMER ORDER ANALYSIS DASHBOARD",
    fontsize=22,
    fontweight="bold"
)

# ------------------------------------------
# CHART 1: REVENUE BY PRODUCT CATEGORY
# ------------------------------------------

axes[0, 0].barh(
    category_summary["Category"],
    category_summary["Total_Revenue"]
)

axes[0, 0].set_title(
    "Revenue by Product Category",
    fontsize=14,
    fontweight="bold"
)

axes[0, 0].set_xlabel("Revenue (£)")
axes[0, 0].invert_yaxis()

# ------------------------------------------
# CHART 2: TOP 10 POPULAR PRODUCTS
# ------------------------------------------

axes[0, 1].barh(
    top_products["Description"].astype(str),
    top_products["Total_Quantity"]
)

axes[0, 1].set_title(
    "Top 10 Most Popular Products",
    fontsize=14,
    fontweight="bold"
)

axes[0, 1].set_xlabel("Quantity Sold")
axes[0, 1].invert_yaxis()

# ------------------------------------------
# CHART 3: CUSTOMER CLASSIFICATION
# ------------------------------------------

axes[1, 0].bar(
    customer_counts.index,
    customer_counts.values
)

axes[1, 0].set_title(
    "Customer Classification",
    fontsize=14,
    fontweight="bold"
)

axes[1, 0].set_xlabel("Customer Category")
axes[1, 0].set_ylabel("Number of Customers")

for i, value in enumerate(customer_counts.values):
    axes[1, 0].text(
        i,
        value,
        str(value),
        ha="center",
        va="bottom"
    )

# ------------------------------------------
# CHART 4: TOP 10 CUSTOMERS BY SPENDING
# ------------------------------------------

axes[1, 1].barh(
    top_customers.index.astype(str),
    top_customers["Total_Spending"]
)

axes[1, 1].set_title(
    "Top 10 Customers by Spending",
    fontsize=14,
    fontweight="bold"
)

axes[1, 1].set_xlabel("Total Spending (£)")
axes[1, 1].set_ylabel("Customer ID")
axes[1, 1].invert_yaxis()

# Improve chart label readability
axes[0, 1].tick_params(
    axis="y",
    labelsize=8
)

axes[1, 1].tick_params(
    axis="y",
    labelsize=9
)

# ==========================================
# FINAL DASHBOARD FORMATTING
# ==========================================

fig.suptitle(
    "CUSTOMER ORDER ANALYSIS DASHBOARD",
    fontsize=22,
    fontweight="bold",
    y=0.98
)

fig.subplots_adjust(
    left=0.18,
    right=0.97,
    top=0.90,
    bottom=0.08,
    hspace=0.45,
    wspace=0.85
)

# Save the complete dashboard
plt.savefig(
    "charts/customer_order_dashboard.png",
    dpi=300,
    bbox_inches="tight"
)

# Display dashboard
plt.show()

# Close figure after displaying
plt.close()

print("\nFINAL DASHBOARD GENERATED SUCCESSFULLY!")
print("Dashboard saved in charts folder!")
