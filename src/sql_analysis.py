
from pathlib import Path
import sqlite3
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent.parent
DB_PATH = PROJECT_DIR / "database" / "retail_sales.db"
REPORT_DIR = PROJECT_DIR / "reports"
REPORT_DIR.mkdir(parents=True, exist_ok=True)

connection = sqlite3.connect(DB_PATH)

queries = {
    "category_analysis": """
        SELECT
            Category,
            ROUND(SUM(Sales), 2) AS Total_Sales,
            ROUND(SUM(Profit), 2) AS Total_Profit,
            SUM(Quantity) AS Total_Quantity
        FROM sales_data
        GROUP BY Category
        ORDER BY Total_Sales DESC;
    """,

    "region_analysis": """
        SELECT
            Region,
            ROUND(SUM(Sales), 2) AS Total_Sales,
            ROUND(SUM(Profit), 2) AS Total_Profit
        FROM sales_data
        GROUP BY Region
        ORDER BY Total_Sales DESC;
    """,

    "top_subcategories": """
        SELECT
            "Sub-Category",
            ROUND(SUM(Sales), 2) AS Total_Sales,
            ROUND(SUM(Profit), 2) AS Total_Profit
        FROM sales_data
        GROUP BY "Sub-Category"
        ORDER BY Total_Profit DESC
        LIMIT 5;
    """,

    "loss_making_subcategories": """
        SELECT
            "Sub-Category",
            ROUND(SUM(Sales), 2) AS Total_Sales,
            ROUND(SUM(Profit), 2) AS Total_Profit
        FROM sales_data
        GROUP BY "Sub-Category"
        HAVING SUM(Profit) < 0
        ORDER BY Total_Profit ASC;
    """,

    "discount_analysis": """
        SELECT
            Discount,
            ROUND(SUM(Sales), 2) AS Total_Sales,
            ROUND(SUM(Profit), 2) AS Total_Profit,
            COUNT(*) AS Total_Records
        FROM sales_data
        GROUP BY Discount
        ORDER BY Discount;
    """
}

try:
    for report_name, query in queries.items():
        result = pd.read_sql_query(query, connection)

        print(f"\n========== {report_name.upper()} ==========")
        print(result.to_string(index=False))

        output_path = REPORT_DIR / f"sql_{report_name}.csv"
        result.to_csv(output_path, index=False)

    print("\nSQL analysis completed successfully!")
    print("All SQL reports saved in the reports folder.")

finally:
    connection.close()
