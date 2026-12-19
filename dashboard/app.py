
from pathlib import Path
import sqlite3

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st


st.set_page_config(
    page_title="Retail Sales Intelligence",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)


st.markdown("""
<style>
    .stApp {
        background-color: #0B1120;
        color: #F1F5F9;
    }

    [data-testid="stSidebar"] {
        background-color: #111C30;
        border-right: 1px solid #26364F;
    }

    .main-title {
        font-size: 34px;
        font-weight: 750;
        color: #F8FAFC;
        margin-bottom: 4px;
    }

    .subtitle {
        color: #94A3B8;
        font-size: 15px;
        margin-bottom: 25px;
    }

    .kpi-card {
        background: linear-gradient(135deg, #16243A, #142D40);
        border: 1px solid #29445B;
        border-radius: 14px;
        padding: 20px;
        min-height: 125px;
    }

    .kpi-label {
        color: #94A3B8;
        font-size: 14px;
        margin-bottom: 10px;
    }

    .kpi-value {
        color: #F8FAFC;
        font-size: 25px;
        font-weight: 750;
    }

    .section-title {
        color: #E2E8F0;
        font-size: 21px;
        font-weight: 650;
        margin-top: 20px;
        margin-bottom: 12px;
    }

    .insight-card {
        background-color: #14243A;
        border-left: 4px solid #14B8A6;
        border-radius: 8px;
        padding: 15px;
        margin-bottom: 10px;
        color: #E2E8F0;
    }

    div[data-testid="stMetric"] {
        background-color: #16243A;
        border: 1px solid #29445B;
        padding: 15px;
        border-radius: 12px;
    }

    div[data-testid="stMetricLabel"] {
        color: #94A3B8;
    }

    div[data-testid="stMetricValue"] {
        color: #F8FAFC;
    }

    h1, h2, h3 {
        color: #F8FAFC !important;
    }

    .stCaption {
        color: #94A3B8;
    }
</style>
""", unsafe_allow_html=True)



PROJECT_DIR = Path(__file__).resolve().parent.parent
DB_PATH = PROJECT_DIR / "database" / "retail_sales.db"


@st.cache_data
def load_data():
    if not DB_PATH.exists():
        raise FileNotFoundError(
            f"Database not found: {DB_PATH}"
        )

    connection = sqlite3.connect(DB_PATH)

    try:
        data = pd.read_sql_query(
            "SELECT * FROM sales_data",
            connection
        )
    finally:
        connection.close()

    return data


try:
    df = load_data()
except Exception as error:
    st.error(f"Unable to load database: {error}")
    st.stop()


st.markdown(
    '<div class="main-title">📊 Retail Sales Intelligence</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Business performance • Revenue analytics • Profitability • Regional insights'
    '</div>',
    unsafe_allow_html=True
)

st.divider()



st.sidebar.title("⚙️ Dashboard Controls")
st.sidebar.caption("Customize your business analysis")

all_categories = sorted(df["Category"].dropna().unique().tolist())
all_regions = sorted(df["Region"].dropna().unique().tolist())
all_segments = sorted(df["Segment"].dropna().unique().tolist())



def reset_filters():
    st.session_state["category_filter"] = all_categories
    st.session_state["region_filter"] = all_regions
    st.session_state["segment_filter"] = all_segments



if "category_filter" not in st.session_state:
    st.session_state["category_filter"] = all_categories

if "region_filter" not in st.session_state:
    st.session_state["region_filter"] = all_regions

if "segment_filter" not in st.session_state:
    st.session_state["segment_filter"] = all_segments



st.sidebar.button(
    "🔄 Reset All Filters",
    on_click=reset_filters,
    width="stretch"
)


categories = st.sidebar.multiselect(
    "Product Category",
    options=all_categories,
    key="category_filter"
)


regions = st.sidebar.multiselect(
    "Sales Region",
    options=all_regions,
    key="region_filter"
)


segments = st.sidebar.multiselect(
    "Customer Segment",
    options=all_segments,
    key="segment_filter"
)


filtered_df = df[
    df["Category"].isin(categories)
    & df["Region"].isin(regions)
    & df["Segment"].isin(segments)
].copy()

st.sidebar.divider()

st.sidebar.metric(
    "Filtered Records",
    f"{len(filtered_df):,}"
)


if filtered_df.empty:
    st.warning(
        "No records match your selected filters. "
        "Please select at least one category, region and segment."
    )
    st.stop()


total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()
total_quantity = filtered_df["Quantity"].sum()
total_records = len(filtered_df)

profit_margin = (
    total_profit / total_sales * 100
    if total_sales != 0 else 0
)


st.markdown(
    '<div class="section-title">Business Overview</div>',
    unsafe_allow_html=True
)

kpi_columns = st.columns(4)

kpis = [
    ("💰 Total Sales", f"${total_sales:,.2f}"),
    ("📈 Total Profit", f"${total_profit:,.2f}"),
    ("📦 Quantity Sold", f"{total_quantity:,}"),
    ("🎯 Profit Margin", f"{profit_margin:.2f}%")
]

for column, (label, value) in zip(kpi_columns, kpis):
    with column:
        st.markdown(
            f"""
            <div class="kpi-card">
                <div class="kpi-label">{label}</div>
                <div class="kpi-value">{value}</div>
            </div>
            """,
            unsafe_allow_html=True
        )

st.caption(
    f"Analysis based on {total_records:,} filtered sales records."
)

st.divider()


CHART_COLORS = [
    "#14B8A6",
    "#38BDF8",
    "#818CF8",
    "#F59E0B",
    "#F472B6",
    "#A78BFA"
]


def style_chart(fig, height=380):
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(
            family="Arial",
            color="#CBD5E1",
            size=12
        ),
        title_font=dict(
            size=17,
            color="#F8FAFC"
        ),
        height=height,
        margin=dict(l=20, r=20, t=65, b=35),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1
        )
    )

    fig.update_xaxes(
        showgrid=False,
        zeroline=False
    )

    fig.update_yaxes(
        gridcolor="#26364F",
        zeroline=False
    )

    return fig


st.markdown(
    '<div class="section-title">📊 Category Performance</div>',
    unsafe_allow_html=True
)

category_data = (
    filtered_df.groupby("Category", as_index=False)
    .agg(
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum")
    )
)

col1, col2 = st.columns(2)

with col1:
    fig_sales = px.bar(
        category_data,
        x="Category",
        y="Sales",
        title="Sales by Category",
        text_auto=",.2s",
        color="Category",
        color_discrete_sequence=CHART_COLORS
    )

    fig_sales.update_traces(
        textposition="outside"
    )

    fig_sales.update_layout(
        showlegend=False,
        yaxis_title="Sales ($)",
        xaxis_title=""
    )

    st.plotly_chart(
        style_chart(fig_sales),
        width="stretch"
    )

with col2:
    fig_profit = px.bar(
        category_data,
        x="Category",
        y="Profit",
        title="Profit by Category",
        text_auto=",.2s",
        color="Category",
        color_discrete_sequence=CHART_COLORS
    )

    fig_profit.update_traces(
        textposition="outside"
    )

    fig_profit.update_layout(
        showlegend=False,
        yaxis_title="Profit ($)",
        xaxis_title=""
    )

    st.plotly_chart(
        style_chart(fig_profit),
        width="stretch"
    )

st.markdown(
    '<div class="section-title">🌍 Regional Performance</div>',
    unsafe_allow_html=True
)

region_data = (
    filtered_df.groupby("Region", as_index=False)
    .agg(
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum")
    )
)

fig_region = go.Figure()

fig_region.add_trace(
    go.Bar(
        x=region_data["Region"],
        y=region_data["Sales"],
        name="Sales",
        marker_color="#38BDF8"
    )
)

fig_region.add_trace(
    go.Bar(
        x=region_data["Region"],
        y=region_data["Profit"],
        name="Profit",
        marker_color="#14B8A6"
    )
)

fig_region.update_layout(
    title="Regional Sales and Profit Comparison",
    barmode="group",
    yaxis_title="Amount ($)"
)

st.plotly_chart(
    style_chart(fig_region),
    width="stretch"
)


st.markdown(
    '<div class="section-title">🏆 Subcategory Performance</div>',
    unsafe_allow_html=True
)

subcategory_data = (
    filtered_df.groupby("Sub-Category", as_index=False)
    .agg(
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum")
    )
)

top5 = (
    subcategory_data
    .sort_values("Profit", ascending=False)
    .head(5)
)

bottom5 = (
    subcategory_data
    .sort_values("Profit", ascending=True)
    .head(5)
)

col1, col2 = st.columns(2)

with col1:
    fig_top = px.bar(
        top5.sort_values("Profit"),
        x="Profit",
        y="Sub-Category",
        orientation="h",
        title="Top 5 Profitable Subcategories",
        text_auto=",.2s",
        color="Profit",
        color_continuous_scale="Teal"
    )

    fig_top.update_layout(
        coloraxis_showscale=False,
        xaxis_title="Profit ($)",
        yaxis_title=""
    )

    st.plotly_chart(
        style_chart(fig_top),
        width="stretch"
    )

with col2:
    fig_bottom = px.bar(
        bottom5.sort_values("Profit"),
        x="Profit",
        y="Sub-Category",
        orientation="h",
        title="Bottom 5 Subcategories by Profit",
        text_auto=",.2s",
        color="Profit",
        color_continuous_scale="Reds"
    )

    fig_bottom.update_layout(
        coloraxis_showscale=False,
        xaxis_title="Profit ($)",
        yaxis_title=""
    )

    st.plotly_chart(
        style_chart(fig_bottom),
        width="stretch"
    )


st.markdown(
    '<div class="section-title">🎯 Discount Analysis</div>',
    unsafe_allow_html=True
)

discount_data = (
    filtered_df.groupby("Discount", as_index=False)
    .agg(
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum"),
        Records=("Profit", "count")
    )
)

fig_discount = px.bar(
    discount_data,
    x="Discount",
    y="Profit",
    title="Profitability Across Discount Levels",
    text_auto=",.2s",
    color="Profit",
    color_continuous_scale="RdYlGn"
)

fig_discount.update_layout(
    coloraxis_showscale=False,
    xaxis_title="Discount Rate",
    yaxis_title="Profit ($)"
)

st.plotly_chart(
    style_chart(fig_discount),
    width="stretch"
)


st.markdown(
    '<div class="section-title">💡 Executive Business Insights</div>',
    unsafe_allow_html=True
)

best_category = category_data.loc[
    category_data["Sales"].idxmax()
]

best_region = region_data.loc[
    region_data["Sales"].idxmax()
]

best_subcategory = subcategory_data.loc[
    subcategory_data["Profit"].idxmax()
]

worst_subcategory = subcategory_data.loc[
    subcategory_data["Profit"].idxmin()
]

insights = [
    (
        f"Highest revenue category: {best_category['Category']} "
        f"with ${best_category['Sales']:,.2f} in sales."
    ),
    (
        f"Leading region: {best_region['Region']} "
        f"with ${best_region['Sales']:,.2f} in sales."
    ),
    (
        f"Most profitable subcategory: {best_subcategory['Sub-Category']} "
        f"with ${best_subcategory['Profit']:,.2f} profit."
    ),
    (
        f"Lowest-profit subcategory: {worst_subcategory['Sub-Category']} "
        f"with ${worst_subcategory['Profit']:,.2f} profit."
    )
]

for insight in insights:
    st.markdown(
        f'<div class="insight-card">💡 {insight}</div>',
        unsafe_allow_html=True
    )


st.markdown(
    '<div class="section-title">📋 Sales Data Explorer</div>',
    unsafe_allow_html=True
)

st.write(
    f"Displaying {len(filtered_df):,} filtered records."
)

st.dataframe(
    filtered_df,
    width="stretch",
    hide_index=True
)

csv_data = filtered_df.to_csv(
    index=False
).encode("utf-8")

st.download_button(
    label="⬇️ Download Filtered Sales Data",
    data=csv_data,
    file_name="retail_sales_analysis.csv",
    mime="text/csv",
    width="stretch"
)


st.divider()

st.markdown(
    """
    <div style="text-align:center; color:#94A3B8; padding:15px;">
        Retail Sales Intelligence Dashboard<br>
        Built with Python • Pandas • SQLite • Streamlit • Plotly
    </div>
    """,
    unsafe_allow_html=True
)
