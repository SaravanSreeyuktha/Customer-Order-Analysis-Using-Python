# ==========================================
# DATASET LOADER
# Supports local files and downloadable URLs
# ==========================================

import pandas as pd
import re
import mimetypes

from pathlib import Path
from io import BytesIO
from urllib.parse import urlparse
from urllib.request import Request, urlopen

from config import DATA_SOURCE, SHEET_NAME, COLUMN_MAPPING


# Standard columns required by the analysis
REQUIRED_COLUMNS = [
    "Invoice",
    "StockCode",
    "Description",
    "Quantity",
    "Price",
    "Customer ID",
    "Country"
]

# Common column names found in ecommerce datasets
COLUMN_ALIASES = {
    "Invoice": [
        "invoice", "invoice no", "invoice number",
        "order id", "order number", "transaction id"
    ],
    "StockCode": [
        "stockcode", "stock code", "product id",
        "product code", "sku", "item id"
    ],
    "Description": [
        "description", "product name", "product",
        "item name", "product description"
    ],
    "Quantity": [
        "quantity", "qty", "units sold",
        "order quantity"
    ],
    "Price": [
        "price", "unit price", "item price",
        "selling price"
    ],
    "Customer ID": [
        "customer id", "customer_id", "customer",
        "client id", "buyer id"
    ],
    "Country": [
        "country", "customer country",
        "shipping country", "destination country"
    ]
}


def normalize_column_name(column):
    """Normalize column names for matching."""
    return re.sub(
        r"[^a-z0-9]",
        "",
        str(column).strip().lower()
    )


def download_dataset(url):
    """Download a dataset from a public downloadable URL."""

    request = Request(
        url,
        headers={"User-Agent": "Mozilla/5.0"}
    )

    with urlopen(request, timeout=120) as response:
        content = response.read()
        content_type = response.headers.get(
            "Content-Type", ""
        )
        content_disposition = response.headers.get(
            "Content-Disposition", ""
        )

    # Identify file extension
    extension = Path(
        urlparse(url).path
    ).suffix.lower()

    if not extension:
        filename_match = re.search(
            r'filename="?([^";]+)',
            content_disposition
        )

        if filename_match:
            extension = Path(
                filename_match.group(1)
            ).suffix.lower()

    if not extension:
        extension = mimetypes.guess_extension(
            content_type.split(";")[0].strip()
        ) or ""

    if not extension:
        raise ValueError(
            "Cannot identify downloaded file type. "
            "Use a direct CSV or Excel download URL."
        )

    return content, extension


def read_dataset(source):
    """Read CSV or Excel from a local path or URL."""

    if source.startswith(("http://", "https://")):
        print("Downloading dataset from URL...")

        content, extension = download_dataset(source)
        file_data = BytesIO(content)

    else:
        print("Loading local dataset...")

        file_path = Path(source)

        if not file_path.is_file():
            raise FileNotFoundError(
                f"Dataset not found: {file_path}"
            )

        extension = file_path.suffix.lower()
        file_data = file_path

    # CSV
    if extension == ".csv":
        try:
            df = pd.read_csv(file_data)
        except UnicodeDecodeError:
            if hasattr(file_data, "seek"):
                file_data.seek(0)

            df = pd.read_csv(
                file_data,
                encoding="latin-1"
            )

    # Excel
    elif extension in [".xlsx", ".xlsm", ".xls"]:
        if SHEET_NAME is None:
            sheets = pd.read_excel(
                file_data,
                sheet_name=None
            )

            non_empty_sheets = [
                sheet
                for sheet in sheets.values()
                if not sheet.empty
            ]

            if not non_empty_sheets:
                raise ValueError(
                    "No data found in Excel workbook."
                )

            df = pd.concat(
                non_empty_sheets,
                ignore_index=True
            )

        else:
            df = pd.read_excel(
                file_data,
                sheet_name=SHEET_NAME
            )

    else:
        raise ValueError(
            f"Unsupported file format: {extension}. "
            "Use CSV or Excel."
        )

    if df.empty:
        raise ValueError("The selected dataset is empty.")

    return df


def standardize_columns(df):
    """Map dataset columns to the standard project columns."""

    normalized_columns = {
        normalize_column_name(column): column
        for column in df.columns
    }

    rename_mapping = {}

    for standard_name in REQUIRED_COLUMNS:

        # First check the user-defined mapping
        configured_name = COLUMN_MAPPING.get(
            standard_name
        )

        if configured_name:
            actual_name = normalized_columns.get(
                normalize_column_name(configured_name)
            )

            if actual_name is None:
                raise ValueError(
                    f"Configured column '{configured_name}' "
                    f"for '{standard_name}' was not found. "
                    f"Available columns: {list(df.columns)}"
                )

        else:
            # Otherwise try automatic column detection
            possible_names = [
                standard_name
            ] + COLUMN_ALIASES[standard_name]

            actual_name = None

            for possible_name in possible_names:
                normalized = normalize_column_name(
                    possible_name
                )

                if normalized in normalized_columns:
                    actual_name = normalized_columns[
                        normalized
                    ]
                    break

        if actual_name is None:
            raise ValueError(
                f"Could not identify the '{standard_name}' "
                f"column.\nAvailable columns: {list(df.columns)}"
                f"\nPlease add its name to COLUMN_MAPPING "
                "in config.py."
            )

        if actual_name != standard_name:
            rename_mapping[actual_name] = standard_name

    df = df.rename(columns=rename_mapping)

    return df

def load_dataset(source=None):
    """Load a selected dataset or use the default config source."""

    if source is None:
        source = DATA_SOURCE
    """Main function called by analysis.py."""

    print("\n===================================")
    print("CUSTOMER ORDER ANALYSIS")
    print("===================================")

    df = read_dataset(DATA_SOURCE)

    print("\nDataset loaded successfully!")

    df = standardize_columns(df)

    print("\nDataset columns validated successfully!")

    print("Total records:", len(df))
    print("Total columns:", len(df.columns))

    print("\nStandardized column names:")
    print(df.columns.tolist())

    print("\nFirst five records:")
    print(df.head())

    return df

# Allow testing this file independently
if __name__ == "__main__":

    try:
        dataset = load_dataset()
        print("\nDATASET LOADER TEST PASSED!")

    except Exception as error:
        print("\nDATASET LOADER ERROR:")
        print(error)
