import tkinter as tk
from tkinter import filedialog, messagebox, simpledialog

def select_dataset_source():

    root = tk.Tk()
    root.withdraw()
    root.attributes("-topmost", True)

    try:
        choice = messagebox.askyesnocancel(
            "Customer Order Analysis",
            "How would you like to load your dataset?\n\n"
            "YES - Downloadable URL\n"
            "NO - Local CSV / Excel file\n"
            "CANCEL - Exit",
            parent=root
        )

        if choice is None:
            raise RuntimeError("Dataset selection cancelled.")

        # Option 1: Online dataset
        if choice:

            url = simpledialog.askstring(
                "Online Dataset",
                "Paste your downloadable CSV or Excel URL:",
                parent=root
            )

            if not url or not url.strip():
                raise ValueError("Dataset URL cannot be empty.")

            url = url.strip()

            if not url.startswith(("http://", "https://")):
                raise ValueError("Please enter a valid HTTP or HTTPS URL.")

            return url

        # Option 2: Local dataset
        file_path = filedialog.askopenfilename(
            title="Select Your Dataset",
            filetypes=[
                ("Supported datasets", "*.csv *.xlsx *.xls *.xlsm"),
                ("CSV files", "*.csv"),
                ("Excel files", "*.xlsx *.xls *.xlsm")
            ],
            parent=root
        )

        if not file_path:
            raise RuntimeError("No dataset selected.")

        return file_path

    finally:
        root.destroy()
