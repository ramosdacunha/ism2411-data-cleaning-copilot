"""
src/data_cleaning.py

Purpose:
This script loads a messy sales CSV, applies cleaning steps, and writes
a cleaned CSV to data/processed/sales_data_clean.csv
"""

import pandas as pd
import os

def load_data(file_path: str) -> pd.DataFrame:
    # Load CSV into DataFrame
    df = pd.read_csv(file_path)
    return df

def clean_column_names(df: pd.DataFrame) -> pd.DataFrame:
    # Lowercase and replace spaces with underscores
    new_cols = {col: col.strip().lower().replace(" ", "_") for col in df.columns}
    df = df.rename(columns=new_cols)
    return df

def strip_text_columns(df: pd.DataFrame, cols: list) -> pd.DataFrame:
    # Trim whitespace from text columns
    for c in cols:
        if c in df.columns:
            df[c] = df[c].astype(str).str.strip()
    return df

def handle_missing_values(df: pd.DataFrame) -> pd.DataFrame:
    # Fill missing numeric values: price -> median, quantity -> 1
    if "price" in df.columns:
        df["price"] = df["price"].astype(str).str.replace(",", "")
        df["price"] = pd.to_numeric(df["price"], errors="coerce")
        median_price = df["price"].median()
        df["price"] = df["price"].fillna(median_price)
    if "quantity" in df.columns:
        df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce").fillna(1).astype(int)
    return df

def remove_invalid_rows(df: pd.DataFrame) -> pd.DataFrame:
    # Remove rows with non-positive price or quantity
    if "price" in df.columns:
        df = df[df["price"] > 0]
    if "quantity" in df.columns:
        df = df[df["quantity"] > 0]
    df = df.dropna(how="all")
    return df

def add_total_sales(df: pd.DataFrame) -> pd.DataFrame:
    if {"price", "quantity"}.issubset(set(df.columns)):
        df["total_sales"] = df["price"] * df["quantity"]
    return df

if __name__ == "__main__":
    raw_path = "data/raw/sales_data_raw.csv"
    cleaned_path = "data/processed/sales_data_clean.csv"

    # 1) Load
    df_raw = load_data(raw_path)

    # 2) Clean column names
    df_clean = clean_column_names(df_raw)

    # 3) Trim whitespace on likely text columns
    df_clean = strip_text_columns(df_clean, ["product_name", "category"])

    # 4) Handle missing values
    df_clean = handle_missing_values(df_clean)

    # 5) Remove invalid rows
    df_clean = remove_invalid_rows(df_clean)

    # 6) Add total sales
    df_clean = add_total_sales(df_clean)

    # Make sure output folder exists and save
    os.makedirs(os.path.dirname(cleaned_path), exist_ok=True)
    df_clean.to_csv(cleaned_path, index=False)

    print("Cleaning complete. First few rows:")
    print(df_clean.head())
