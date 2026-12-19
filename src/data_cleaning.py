
from pathlib import Path
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent.parent

RAW_PATH = PROJECT_DIR / "data" / "raw" / "superstore.csv"
PROCESSED_DIR = PROJECT_DIR / "data" / "processed"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(RAW_PATH, encoding="utf-8-sig")

print("\n========== DATA CLEANING STARTED ==========")

df.columns = df.columns.str.strip()

text_columns = df.select_dtypes(include=["object", "str"]).columns

for column in text_columns:
    df[column] = df[column].str.strip()

print("\nMissing values before cleaning:")
print(df.isnull().sum())

duplicate_rows = df[df.duplicated(keep=False)].copy()

duplicate_count = df.duplicated().sum()

print("\nExact duplicate rows detected:", duplicate_count)

duplicate_path = PROCESSED_DIR / "duplicate_records.csv"
duplicate_rows.to_csv(duplicate_path, index=False)

df_cleaned = df.drop_duplicates().copy()

numeric_columns = ["Sales", "Quantity", "Discount", "Profit"]

for column in numeric_columns:
    df_cleaned[column] = pd.to_numeric(
        df_cleaned[column],
        errors="coerce"
    )

print("\nInvalid numerical values:")
print(df_cleaned[numeric_columns].isnull().sum())

print("\nNegative sales records:", (df_cleaned["Sales"] < 0).sum())
print("Non-positive quantities:", (df_cleaned["Quantity"] <= 0).sum())
print(
    "Discount outside 0 to 1:",
    ((df_cleaned["Discount"] < 0) |
     (df_cleaned["Discount"] > 1)).sum()
)

cleaned_path = PROCESSED_DIR / "superstore_cleaned.csv"

df_cleaned.to_csv(cleaned_path, index=False)

report_path = PROCESSED_DIR / "data_quality_report.txt"

with open(report_path, "w", encoding="utf-8") as report:

    report.write("RETAIL SALES DATA QUALITY REPORT\n")
    report.write("=" * 40 + "\n\n")

    report.write(f"Original rows: {len(df)}\n")
    report.write(f"Original columns: {len(df.columns)}\n")
    report.write(f"Duplicate rows removed: {duplicate_count}\n")
    report.write(f"Cleaned rows: {len(df_cleaned)}\n")

    report.write("\nMissing values:\n")
    report.write(df_cleaned.isnull().sum().to_string())

    report.write("\n\nData types:\n")
    report.write(df_cleaned.dtypes.to_string())

print("\n========== CLEANING COMPLETED ==========")

print("Original rows:", len(df))
print("Cleaned rows:", len(df_cleaned))
print("Duplicates removed:", duplicate_count)

print("\nFiles saved:")
print(cleaned_path)
print(duplicate_path)
print(report_path)
