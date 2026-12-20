# Name: Sugandh Vishwakarma
# Roll Number: 11762
# Unit: Unit 5
# Question Number: 5.1 - End-to-End Sales Data Cleaning & Aggregation

import numpy as np
import pandas as pd


def main():
    data = {
        "Order_ID": [101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 103, 108],
        "Date": [
            "2026-01-05", "2026-01-06", "2026-01-07", "2026-01-08", "2026-01-10",
            "2026-01-12", "2026-01-15", "2026-01-18", "2026-01-20", "2026-01-22",
            "2026-01-24", "2026-01-25", "2026-01-27", "2026-01-28", "2026-01-30",
            "2026-01-07", "2026-01-18",
        ],
        "Region": [
            "North", "South", "East", "West", "North",
            "South", np.nan, "West", "East", "North",
            "South", "East", "West", np.nan, "North",
            "East", "West",
        ],
        "Category": [
            "Electronics", "Clothing", "Electronics", "Furniture", "Clothing",
            "Electronics", "Furniture", "Clothing", "Furniture", "Electronics",
            "Clothing", "Electronics", "Furniture", "Clothing", "Electronics",
            "Electronics", "Clothing",
        ],
        "Product": [
            "Laptop", "Jacket", "Headphones", "Chair", "T-Shirt",
            "Smartphone", "Table", "Jeans", "Sofa", "Tablet",
            "Sneakers", "Monitor", "Desk", "Cap", "Keyboard",
            "Headphones", "Jeans",
        ],
        "Units_Sold": [2, 5, 10, 3, np.nan, 4, 2, 6, 1, 3, 4, np.nan, 2, 8, 5, 10, 6],
        "Unit_Price": [55000, 2500, 1500, 4500, 800, 30000, np.nan, 1800, 25000, 22000, 3200, 12000, 9000, 500, np.nan, 1500, 1800],
    }

    df = pd.DataFrame(data)
    print("=== Raw Dataset Info ===")
    print(f"Initial shape: {df.shape}")
    print(f"Duplicate rows: {df.duplicated().sum()}")
    print("Missing values per column:\n", df.isna().sum())

    # 1. Remove duplicate rows
    df = df.drop_duplicates().copy()

    # 2. Impute missing values with mode (categorical) and median (numerical)
    df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
    df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
    df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())

    # 3. Compute Total_Sales using Series arithmetic
    df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

    print("\n=== Cleaned Dataset (First 5 Rows via iloc) ===")
    print(df.iloc[:5])

    # 4. Filter using loc
    high_value = df.loc[df["Total_Sales"] >= 20000, ["Order_ID", "Region", "Category", "Product", "Total_Sales"]]
    print("\n=== High-Value Orders (Total_Sales >= 20,000) ===")
    print(high_value)

    # 5. Grouped summaries
    region_summary = df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"])
    category_summary = df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"])

    print("\n=== Sales Summary by Region ===")
    print(region_summary)

    print("\n=== Sales Summary by Category ===")
    print(category_summary)

    print("\n=== Statistical Description ===")
    print(df[["Units_Sold", "Unit_Price", "Total_Sales"]].describe())


if __name__ == "__main__":
    main()
