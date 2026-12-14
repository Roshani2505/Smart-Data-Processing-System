import pandas as pd


def analyze_data(df):

    # Create a copy of dataset
    df = df.copy()

    # Calculate total sales
    df["Total_Sales"] = df["Quantity"] * df["Unit_Price"]

    # Calculate summary
    summary = {
        "total_orders": len(df),
        "total_revenue": df["Total_Sales"].sum(),
        "average_order_value": df["Total_Sales"].mean()
    }

    # Region-wise sales
    region_sales = (
        df.groupby("Region")["Total_Sales"]
        .sum()
        .reset_index()
        .sort_values("Total_Sales", ascending=False)
    )

    # Product-wise sales
    product_sales = (
        df.groupby("Product")["Quantity"]
        .sum()
        .reset_index()
        .sort_values("Quantity", ascending=False)
    )

    return df, summary, region_sales, product_sales


# Run independently from terminal
if __name__ == "__main__":

    df = pd.read_csv("processed_data/cleaned_sales_data.csv")

    df, summary, region_sales, product_sales = analyze_data(df)

    print("\n===== SALES DATA ANALYSIS =====")

    print("\nTotal Orders:", summary["total_orders"])

    print("\nTotal Revenue:", summary["total_revenue"])

    print("\nAverage Order Value:", summary["average_order_value"])

    print("\nSales by Region:")
    print(region_sales)

    print("\nTop Selling Products:")
    print(product_sales)