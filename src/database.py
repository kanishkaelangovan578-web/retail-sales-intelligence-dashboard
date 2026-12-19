
from pathlib import Path
import sqlite3
import pandas as pd


PROJECT_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = PROJECT_DIR / "data" / "processed" / "superstore_cleaned.csv"
DATABASE_DIR = PROJECT_DIR / "database"

DATABASE_DIR.mkdir(parents=True, exist_ok=True)

DB_PATH = DATABASE_DIR / "retail_sales.db"


df = pd.read_csv(DATA_PATH, encoding="utf-8-sig")


connection = sqlite3.connect(DB_PATH)

try:
    
    df.to_sql(
        "sales_data",
        connection,
        if_exists="replace",
        index=False
    )

    print("\n========== DATABASE CREATED ==========")

    
    result = pd.read_sql_query(
        "SELECT COUNT(*) AS total_records FROM sales_data",
        connection
    )

    print("\nTotal records in database:")
    print(result.to_string(index=False))

    
    categories = pd.read_sql_query(
        """
        SELECT DISTINCT Category
        FROM sales_data
        ORDER BY Category
        """,
        connection
    )

    print("\nAvailable categories:")
    print(categories.to_string(index=False))

    
    summary = pd.read_sql_query(
        """
        SELECT
            ROUND(SUM(Sales), 2) AS total_sales,
            ROUND(SUM(Profit), 2) AS total_profit,
            SUM(Quantity) AS total_quantity
        FROM sales_data
        """,
        connection
    )

    print("\nSQL Business Summary:")
    print(summary.to_string(index=False))

finally:
    connection.close()

print("\nDatabase creation completed successfully!")
