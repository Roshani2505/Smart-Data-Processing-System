import mysql.connector
import pandas as pd

try:
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Roshani@2505",
        database="smart_data_db"
    )

    query = "SELECT * FROM sales_data"

    df = pd.read_sql(query, connection)

    print("\nSales Data Retrieved Successfully!")
    print(df)

    print("\nTotal Records:", len(df))

except mysql.connector.Error as error:
    print("Database Error:", error)

finally:
    if 'connection' in locals() and connection.is_connected():
        connection.close()