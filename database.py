import mysql.connector
import pandas as pd
import os


def save_to_mysql(df):

    connection = None
    cursor = None

    try:
        # Get password securely from environment variable
        password = os.getenv("MYSQL_PASSWORD")

        if not password:
            raise ValueError("MYSQL_PASSWORD environment variable is not set.")

        # Connect to MySQL
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password=password,
            database="smart_data_db"
        )

        cursor = connection.cursor()

        # SQL query
        query = """
        INSERT IGNORE INTO sales_data
        (Order_ID, Customer_Name, Product, Category,
         Quantity, Unit_Price, Region, Order_Date)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """

        # Required columns
        columns = [
            "Order_ID",
            "Customer_Name",
            "Product",
            "Category",
            "Quantity",
            "Unit_Price",
            "Region",
            "Order_Date"
        ]

        # Validate columns
        if not all(column in df.columns for column in columns):
            raise ValueError("Dataset does not contain all required columns.")

        # Arrange columns in correct order
        df = df[columns].copy()

        # Handle missing values
        df = df.astype(object).where(pd.notna(df), None)

        # Convert DataFrame into records
        records = list(df.itertuples(index=False, name=None))

        # Insert records (skip existing Order_ID values)
        cursor.executemany(query, records)

        connection.commit()

        return cursor.rowcount

    except Exception as error:

        if connection and connection.is_connected():
            connection.rollback()

        raise error

    finally:

        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()