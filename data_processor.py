import os
import pandas as pd


def clean_data(data):

    # Create a copy of original dataset
    data = data.copy()

    original_records = len(data)

    # Identify missing values before cleaning
    missing_values = data.isnull().sum().to_dict()

    # Handle missing values
    if "Customer_Name" in data.columns:
        data["Customer_Name"] = data["Customer_Name"].fillna("Unknown")

    if "Quantity" in data.columns:
        data["Quantity"] = data["Quantity"].fillna(
            data["Quantity"].median()
        )

    if "Region" in data.columns:
        data["Region"] = data["Region"].fillna("Not Specified")

    # Remove duplicate records
    duplicate_records = data.duplicated(
        subset=[
            "Customer_Name",
            "Product",
            "Category",
            "Quantity",
            "Unit_Price",
            "Region",
            "Order_Date"
        ]
    ).sum()

    data = data.drop_duplicates(
        subset=[
            "Customer_Name",
            "Product",
            "Category",
            "Quantity",
            "Unit_Price",
            "Region",
            "Order_Date"
        ]
    )

    # Data validation
    invalid_order_id = data["Order_ID"].isnull().sum()
    invalid_quantity = (data["Quantity"] <= 0).sum()
    invalid_price = (data["Unit_Price"] <= 0).sum()

    # Store cleaning statistics
    stats = {
        "original_records": original_records,
        "processed_records": len(data),
        "missing_values": missing_values,
        "duplicate_records": int(duplicate_records),
        "invalid_order_ids": int(invalid_order_id),
        "invalid_quantities": int(invalid_quantity),
        "invalid_prices": int(invalid_price)
    }

    return data, stats


# Run independently when executed from terminal
if __name__ == "__main__":

    data = pd.read_csv("data/sales_data.csv")

    cleaned_data, stats = clean_data(data)

    os.makedirs("processed_data", exist_ok=True)

    cleaned_data.to_csv(
        "processed_data/cleaned_sales_data.csv",
        index=False
    )

    print("\nDATA PROCESSING COMPLETED")
    print("Original Records:", stats["original_records"])
    print("Processed Records:", stats["processed_records"])
    print("Duplicate Records:", stats["duplicate_records"])

    print("\nDATA VALIDATION")
    print("Invalid Order IDs:", stats["invalid_order_ids"])
    print("Invalid Quantities:", stats["invalid_quantities"])
    print("Invalid Prices:", stats["invalid_prices"])

    print("\nCleaned File Saved Successfully!")