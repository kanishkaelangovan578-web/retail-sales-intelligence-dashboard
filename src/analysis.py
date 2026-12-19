
from pathlib import Path
import pandas as pd


PROJECT_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = PROJECT_DIR / "data" / "processed" / "superstore_cleaned.csv"
REPORT_DIR = PROJECT_DIR / "reports"

REPORT_DIR.mkdir(parents=True, exist_ok=True)


df = pd.read_csv(DATA_PATH, encoding="utf-8-sig")

print("\n========== RETAIL SALES ANALYSIS ==========")

total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_quantity = df["Quantity"].sum()

average_sales = df["Sales"].mean()

profit_margin = (
    (total_profit / total_sales) * 100
    if total_sales != 0 else 0
)

print("\n1. OVERALL BUSINESS PERFORMANCE")

print(f"Total Sales: {total_sales:,.2f}")
print(f"Total Profit: {total_profit:,.2f}")
print(f"Total Quantity Sold: {total_quantity:,}")
print(f"Average Sales per Record: {average_sales:,.2f}")
print(f"Profit Margin: {profit_margin:.2f}%")


category_analysis = (
    df.groupby("Category")
    .agg(
        Total_Sales=("Sales", "sum"),
        Total_Profit=("Profit", "sum"),
        Total_Quantity=("Quantity", "sum")
    )
    .reset_index()
)

category_analysis["Profit_Margin"] = (
    category_analysis["Total_Profit"]
    / category_analysis["Total_Sales"] * 100
)

category_analysis = category_analysis.sort_values(
    by="Total_Sales",
    ascending=False
)

print("\n2. CATEGORY-WISE ANALYSIS")
print(category_analysis.to_string(index=False))


region_analysis = (
    df.groupby("Region")
    .agg(
        Total_Sales=("Sales", "sum"),
        Total_Profit=("Profit", "sum"),
        Total_Quantity=("Quantity", "sum")
    )
    .reset_index()
)

region_analysis["Profit_Margin"] = (
    region_analysis["Total_Profit"]
    / region_analysis["Total_Sales"] * 100
)

region_analysis = region_analysis.sort_values(
    by="Total_Sales",
    ascending=False
)

print("\n3. REGIONAL ANALYSIS")
print(region_analysis.to_string(index=False))

segment_analysis = (
    df.groupby("Segment")
    .agg(
        Total_Sales=("Sales", "sum"),
        Total_Profit=("Profit", "sum"),
        Total_Quantity=("Quantity", "sum")
    )
    .reset_index()
)

segment_analysis["Profit_Margin"] = (
    segment_analysis["Total_Profit"]
    / segment_analysis["Total_Sales"] * 100
)

segment_analysis = segment_analysis.sort_values(
    by="Total_Sales",
    ascending=False
)

print("\n4. CUSTOMER SEGMENT ANALYSIS")
print(segment_analysis.to_string(index=False))


subcategory_analysis = (
    df.groupby("Sub-Category")
    .agg(
        Total_Sales=("Sales", "sum"),
        Total_Profit=("Profit", "sum"),
        Total_Quantity=("Quantity", "sum")
    )
    .reset_index()
)

subcategory_analysis["Profit_Margin"] = (
    subcategory_analysis["Total_Profit"]
    / subcategory_analysis["Total_Sales"] * 100
)

subcategory_analysis = subcategory_analysis.sort_values(
    by="Total_Profit",
    ascending=False
)

print("\n5. TOP 5 SUB-CATEGORIES BY PROFIT")
print(subcategory_analysis.head(5).to_string(index=False))

print("\n6. BOTTOM 5 SUB-CATEGORIES BY PROFIT")
print(subcategory_analysis.tail(5).to_string(index=False))


discount_analysis = (
    df.groupby("Discount")
    .agg(
        Total_Sales=("Sales", "sum"),
        Total_Profit=("Profit", "sum"),
        Record_Count=("Profit", "count")
    )
    .reset_index()
)

print("\n7. DISCOUNT ANALYSIS")
print(discount_analysis.to_string(index=False))


category_analysis.to_csv(
    REPORT_DIR / "category_analysis.csv",
    index=False
)

region_analysis.to_csv(
    REPORT_DIR / "region_analysis.csv",
    index=False
)

segment_analysis.to_csv(
    REPORT_DIR / "segment_analysis.csv",
    index=False
)

subcategory_analysis.to_csv(
    REPORT_DIR / "subcategory_analysis.csv",
    index=False
)

discount_analysis.to_csv(
    REPORT_DIR / "discount_analysis.csv",
    index=False
)


best_category = category_analysis.loc[
    category_analysis["Total_Sales"].idxmax()
]

best_region = region_analysis.loc[
    region_analysis["Total_Sales"].idxmax()
]

best_segment = segment_analysis.loc[
    segment_analysis["Total_Sales"].idxmax()
]

best_profit_subcategory = subcategory_analysis.loc[
    subcategory_analysis["Total_Profit"].idxmax()
]

worst_profit_subcategory = subcategory_analysis.loc[
    subcategory_analysis["Total_Profit"].idxmin()
]

insights = f"""
# Retail Sales Business Insights

## Overall Performance

- Total Sales: {total_sales:,.2f}
- Total Profit: {total_profit:,.2f}
- Total Quantity Sold: {total_quantity:,}
- Average Sales per Record: {average_sales:,.2f}
- Overall Profit Margin: {profit_margin:.2f}%

## Key Findings

1. Highest sales category: {best_category['Category']}
2. Highest sales region: {best_region['Region']}
3. Highest sales customer segment: {best_segment['Segment']}
4. Most profitable sub-category: {best_profit_subcategory['Sub-Category']}
5. Lowest-profit sub-category: {worst_profit_subcategory['Sub-Category']}

## Important Note

This dataset does not include order dates, order IDs or customer IDs.
Therefore, monthly trends and individual customer analysis are not included.

All findings are based on the cleaned dataset.
"""

with open(
    REPORT_DIR / "insights.md",
    "w",
    encoding="utf-8"
) as file:
    file.write(insights)

print("\n========== ANALYSIS COMPLETED ==========")
print("Analysis files saved inside the reports folder.")
