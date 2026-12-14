import pandas as pd

# Read CSV file
data = pd.read_csv("data/sales_data.csv")

# Display complete dataset
print("SALES DATA")
print(data)

# Display first 5 records
print("\nFIRST 5 RECORDS:")
print(data.head())

# Display dataset information
print("\nDATASET INFORMATION:")
print(data.info())

# Display total number of rows and columns
print("\nDATASET SHAPE:")
print(data.shape)
