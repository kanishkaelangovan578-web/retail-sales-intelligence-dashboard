# 📊 Retail Sales Intelligence Dashboard

An end-to-end Retail Sales Analytics project built using **Python, Pandas, NumPy, SQL, SQLite, Streamlit and Plotly**.

This project analyzes retail sales data to understand business performance, product profitability, regional performance and discount-related trends through an interactive dashboard.

## 🚀 Project Overview

The Retail Sales Intelligence Dashboard transforms raw retail data into meaningful business insights.

It includes:
- Data inspection and quality checking
- Data cleaning and preprocessing
- Exploratory Data Analysis (EDA)
- SQL-based business analysis
- SQLite database integration
- Interactive dashboard with filters
- Business performance KPIs
- Data visualization and CSV export

## 📸 Dashboard Preview

![Retail Sales Intelligence Dashboard](screenshots/retail_dashboard.png)

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical operations |
| SQLite | Database management |
| SQL | Business queries |
| Streamlit | Interactive dashboard |
| Plotly | Interactive visualizations |
| Git | Version control |
| GitHub | Project hosting |

## 📁 Project Structure

```text
retail-sales-analytics/
│
├── dashboard/
│   └── app.py
│
├── data/
│   ├── raw/
│   │   └── superstore.csv
│   └── processed/
│       ├── superstore_cleaned.csv
│       ├── duplicate_records.csv
│       └── data_quality_report.txt
│
├── database/
│   └── retail_sales.db
│
├── reports/
│   ├── insights.md
│   ├── category_analysis.csv
│   ├── region_analysis.csv
│   ├── segment_analysis.csv
│   ├── subcategory_analysis.csv
│   ├── discount_analysis.csv
│   ├── sql_category_analysis.csv
│   ├── sql_region_analysis.csv
│   ├── sql_top_subcategories.csv
│   ├── sql_loss_making_subcategories.csv
│   └── sql_discount_analysis.csv
│
├── screenshots/
│   └── retail_dashboard.png
│
├── src/
│   ├── inspect_data.py
│   ├── data_cleaning.py
│   ├── analysis.py
│   ├── database.py
│   └── sql_analysis.py
│
├── .gitignore
├── requirements.txt
└── README.md
```

## 📊 Dataset Information

The project uses a Sample Superstore retail dataset containing 9,993 original records and 13 columns.

The dataset includes:
- Ship Mode
- Segment
- Country
- City
- State
- Postal Code
- Region
- Category
- Sub-Category
- Sales
- Quantity
- Discount
- Profit

After removing 17 exact duplicate rows, the cleaned dataset contains **9,976 records**.

## 🧹 Data Cleaning

The data preprocessing process includes:

1. Loading the original CSV dataset.
2. Inspecting columns, data types and missing values.
3. Removing unnecessary whitespace.
4. Identifying and recording duplicate rows.
5. Removing exact duplicate rows from the working dataset.
6. Validating numerical columns.
7. Checking invalid sales, quantities and discount values.
8. Exporting the cleaned dataset and quality report.

## 📈 Key Business Results

The following results are based on the cleaned dataset:

| KPI | Result |
|---|---:|
| Total Sales | $2,295,952.43 |
| Total Profit | $286,168.47 |
| Total Quantity Sold | 37,818 |
| Overall Profit Margin | 12.46% |
| Cleaned Records | 9,976 |

## 🔍 Key Business Insights

- Technology generated the highest sales and total profit among the three product categories.
- Furniture recorded a relatively low profit margin of approximately 2.49%.
- The West region generated the highest sales and profit.
- Home Office had the highest profit margin among customer segments.
- Tables were the largest loss-making subcategory.
- Higher discount levels were associated with negative profit in several discount groups.

**Note:** Discount and profitability patterns show associations, not proof that discounts alone caused losses.

## 📊 Dashboard Features

The interactive dashboard includes:

- Total Sales KPI
- Total Profit KPI
- Quantity Sold KPI
- Profit Margin KPI
- Product category filters
- Regional filters
- Customer segment filters
- Reset All Filters option
- Sales by Category chart
- Profit by Category chart
- Regional Sales and Profit comparison
- Top 5 profitable subcategories
- Bottom 5 subcategories by profit
- Discount analysis
- Executive business insights
- Filtered sales data explorer
- CSV download functionality

## ⚙️ Installation and Execution

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd retail-sales-analytics
```

### 2. Create a virtual environment

```powershell
python -m venv .venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### 5. Generate the cleaned dataset

```powershell
python src/inspect_data.py
python src/data_cleaning.py
```

### 6. Generate analysis reports

```powershell
python src/analysis.py
```

### 7. Create the SQLite database

```powershell
python src/database.py
```

### 8. Run SQL analysis

```powershell
python src/sql_analysis.py
```

### 9. Launch the dashboard

```powershell
python -m streamlit run dashboard/app.py
```

Open the local URL displayed in your terminal, usually:

```text
http://localhost:8501
```

## 🎯 Project Objective

The main objective is to demonstrate practical skills in data analytics, data preprocessing, SQL querying, database integration and interactive business intelligence dashboard development.

## 🔮 Future Enhancements

- Power BI dashboard integration
- Advanced business performance metrics
- Automated data refresh
- Predictive sales analytics
- Machine learning-based profit prediction

## 👨‍💻 Author

**Data Analytics Portfolio Project**

Built using Python, SQL, Streamlit and Plotly.