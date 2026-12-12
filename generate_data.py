# ==================================================
# CUSTOMER ORDER ANALYSIS
# DATASET GENERATION
# ==================================================

import pandas as pd
from pathlib import Path

print("\n======================================")
print("CUSTOMER ORDER ANALYSIS - DATA GENERATION")
print("======================================")

# --------------------------------------------------
# STEP 1: Define file paths
# --------------------------------------------------

input_file = Path("data/raw/online_retail_II.xlsx")
output_file = Path("orders.csv")

# --------------------------------------------------
# STEP 2: Check whether the dataset exists
# --------------------------------------------------

if not input_file.exists():
    raise FileNotFoundError(
        f"Dataset not found: {input_file}"
    )

print("\nOriginal dataset found!")
print("Loading Excel dataset...")

# --------------------------------------------------
# STEP 3: Read all Excel sheets
# --------------------------------------------------

try:

    excel_sheets = pd.read_excel(
        input_file,
        sheet_name=None
    )

    dataframes = []

    for sheet_name, df in excel_sheets.items():

        print(f"\nReading sheet: {sheet_name}")
        print("Records:", len(df))

        # Remove completely empty rows
        df = df.dropna(how="all")

        if not df.empty:
            dataframes.append(df)

    # --------------------------------------------------
    # STEP 4: Combine all sheets
    # --------------------------------------------------

    if not dataframes:
        raise ValueError("No valid data found in Excel sheets.")

    orders_df = pd.concat(
        dataframes,
        ignore_index=True
    )

    # --------------------------------------------------
    # STEP 5: Save combined dataset
    # --------------------------------------------------

    orders_df.to_csv(
        output_file,
        index=False,
        encoding="utf-8"
    )

    # --------------------------------------------------
    # STEP 6: Display dataset information
    # --------------------------------------------------

    print("\n======================================")
    print("DATASET GENERATED SUCCESSFULLY!")
    print("======================================")

    print("\nTotal records:", len(orders_df))
    print("Total columns:", len(orders_df.columns))

    print("\nColumn names:")
    print(orders_df.columns.tolist())

    print("\nFirst five records:")
    print(orders_df.head().to_string(index=False))

    print("\nMissing values:")
    print(orders_df.isnull().sum())

    print("\nOutput file:", output_file.resolve())

    print("\n======================================")
    print("DATA GENERATION COMPLETED!")
    print("======================================")

except Exception as error:

    print("\nDATA GENERATION FAILED!")
    print("Error:", error)

    raise
