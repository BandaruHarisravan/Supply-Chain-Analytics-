
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# =========================================================
# PAGE SETTINGS
# =========================================================
st.set_page_config(
    page_title="Supply Chain Analytics",
    page_icon="📦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================================
# CHARCOAL & BRONZE THEME
# =========================================================
BG = "#191A1D"
PANEL = "#242629"
HEADER = "#493827"
FONT = "#F5EFE6"
MUTED = "#D8C5AC"
BRONZE = "#D99A43"
AMBER = "#F5A623"

st.markdown("""
<style>
.stApp {
    background: #191A1D;
    color: #F5EFE6;
}

[data-testid="stHeader"] {
    background: rgba(25,26,29,0.96);
}

.block-container {
    max-width: 100%;
    padding: 0.30rem 0.75rem 0.20rem 0.75rem;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #29231D 0%, #191A1D 100%);
    border-right: 1px solid rgba(217,154,67,0.35);
}

[data-testid="stSidebar"] > div:first-child {
    padding: 0.45rem 0.75rem 0.5rem 0.75rem;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #F5C477;
}

[data-testid="stSidebar"] label,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span {
    color: #F5EFE6;
}

[data-testid="stSidebar"] [data-testid="stWidgetLabel"] p {
    font-size: 0.82rem;
    margin-bottom: 0.15rem;
}

[data-testid="stSidebar"] [data-testid="stMultiSelect"] {
    margin-bottom: -0.25rem;
}

.hero {
    background: linear-gradient(105deg, #493827 0%, #30271F 58%, #242629 100%);
    border: 1px solid rgba(245,166,35,0.48);
    border-radius: 12px;
    padding: 7px 12px 6px 12px;
    margin: 0 0 8px 0;
    text-align: center;
}

.hero h1 {
    color: #FFF9F0 !important;
    font-size: clamp(1.25rem, 1.8vw, 1.65rem);
    line-height: 1.15;
    margin: 0 0 3px 0;
    font-weight: 850;
    letter-spacing: 1.2px;
}

.hero h1 span {
    color: #F5A623 !important;
}

.hero p {
    color: #F0D7B5;
    font-size: 0.72rem;
    letter-spacing: 1px;
    margin: 0;
}

[data-testid="stMetric"] {
    background: linear-gradient(145deg, #30271F, #242629 78%);
    border: 1px solid rgba(217,154,67,0.48);
    border-radius: 10px;
    padding: 5px 9px;
    min-height: 60px;
}

[data-testid="stMetricLabel"] {
    color: #E7CDAA !important;
    font-size: 0.72rem !important;
}

[data-testid="stMetricValue"] {
    color: #FFF9F0 !important;
    font-size: 1.25rem !important;
    line-height: 1.2 !important;
}

[data-testid="stPlotlyChart"] {
    background: #242629;
    border: 1px solid rgba(217,154,67,0.30);
    border-radius: 10px;
    padding: 2px 4px 0 4px;
    margin-bottom: 2px;
}

[data-testid="stVerticalBlock"] {
    gap: 0.35rem;
}

[data-baseweb="select"] > div {
    background-color: #242629;
    border-color: #8D622F;
}

[data-testid="stDateInput"] input {
    background-color: #242629;
    color: #F5EFE6;
}

@media (max-width: 1100px) {
    .block-container {
        padding-left: 0.6rem;
        padding-right: 0.6rem;
    }

    .hero {
        padding: 8px;
    }
}
</style>

<div class="hero">
    <h1>SUPPLY CHAIN <span>ANALYTICS</span></h1>
    <p>SALES &nbsp; • &nbsp; PROFITABILITY &nbsp; • &nbsp; LOGISTICS &nbsp; • &nbsp; CUSTOMER INSIGHTS</p>
</div>
""", unsafe_allow_html=True)


# =========================================================
# DATA LOADING
# =========================================================
@st.cache_data
def load_data():

    project_root = Path(__file__).resolve().parent.parent

    dataset_path = (
        project_root / "dataset" / "DataCoSupplyChainDataset.csv"
    )

    data = pd.read_csv(
        dataset_path,
        encoding="latin1"
    )

    data["order date (DateOrders)"] = pd.to_datetime(
        data["order date (DateOrders)"],
        errors="coerce"
    )

    data["shipping date (DateOrders)"] = pd.to_datetime(
        data["shipping date (DateOrders)"],
        errors="coerce"
    )

    return data


try:
    df = load_data()

except Exception as error:
    st.error(f"Could not load the dataset: {error}")
    st.stop()


# =========================================================
# LEFT SIDEBAR: BANNER + ALL FIVE FILTERS
# =========================================================
banner_path = (
    Path(__file__).resolve().parent
    / "assets"
    / "supply_chain_banner.png"
)

if banner_path.exists():

    st.sidebar.image(
        str(banner_path),
        use_container_width=True
    )

else:

    st.sidebar.warning(
        "Banner image not found. Add supply_chain_banner.png to dashboard/assets."
    )


st.sidebar.markdown("### DASHBOARD FILTERS")

st.sidebar.caption(
    "Choose filters to update all KPIs and charts."
)


min_date = df[
    "order date (DateOrders)"
].min().date()

max_date = df[
    "order date (DateOrders)"
].max().date()


# 1. MARKET FILTER
selected_markets = st.sidebar.multiselect(
    "Market",
    options=sorted(df["Market"].dropna().unique()),
    default=[],
    key="market_filter",
    placeholder="All markets"
)


# 2. ORDER REGION FILTER
selected_regions = st.sidebar.multiselect(
    "Order Region",
    options=sorted(df["Order Region"].dropna().unique()),
    default=[],
    key="region_filter",
    placeholder="All regions"
)


# 3. PRODUCT CATEGORY FILTER
selected_categories = st.sidebar.multiselect(
    "Product Category",
    options=sorted(df["Category Name"].dropna().unique()),
    default=[],
    key="category_filter",
    placeholder="All categories"
)


# 4. CUSTOMER SEGMENT FILTER
selected_segments = st.sidebar.multiselect(
    "Customer Segment",
    options=sorted(df["Customer Segment"].dropna().unique()),
    default=[],
    key="segment_filter",
    placeholder="All segments"
)


# 5. ORDER DATE FILTER
selected_dates = st.sidebar.date_input(
    "Order Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date,
    key="date_filter"
)


# =========================================================
# APPLY FILTERS - FIXED BOOLEAN MASK
# =========================================================

# Start with every row included.
filter_mask = pd.Series(
    True,
    index=df.index
)

# Apply only filters that have selections.
if selected_markets:
    filter_mask &= df["Market"].isin(selected_markets)

if selected_regions:
    filter_mask &= df["Order Region"].isin(selected_regions)

if selected_categories:
    filter_mask &= df["Category Name"].isin(selected_categories)

if selected_segments:
    filter_mask &= df["Customer Segment"].isin(selected_segments)


# Apply the Boolean mask.
filtered_df = df.loc[filter_mask].copy()


# Apply date filter.
if isinstance(selected_dates, (tuple, list)) and len(selected_dates) == 2:

    start_date, end_date = selected_dates

elif selected_dates:

    start_date = end_date = selected_dates

else:

    start_date, end_date = min_date, max_date


filtered_df = filtered_df[
    (
        filtered_df["order date (DateOrders)"]
        >= pd.Timestamp(start_date)
    )
    &
    (
        filtered_df["order date (DateOrders)"]
        < pd.Timestamp(end_date) + pd.Timedelta(days=1)
    )
]


if filtered_df.empty:

    st.warning(
        "No records match the selected filters. Please adjust the filters."
    )

    st.stop()


# =========================================================
# KPI CARDS
# =========================================================
total_sales = filtered_df["Sales"].sum()

total_profit = filtered_df[
    "Order Profit Per Order"
].sum()

total_orders = filtered_df["Order Id"].nunique()

total_customers = filtered_df["Customer Id"].nunique()


kpi_cols = st.columns(4, gap="small")

kpi_values = [
    ("Total Sales", f"${total_sales:,.0f}"),
    ("Total Profit", f"${total_profit:,.0f}"),
    ("Total Orders", f"{total_orders:,}"),
    ("Total Customers", f"{total_customers:,}")
]


for col, (label, value) in zip(kpi_cols, kpi_values):

    with col:
        st.metric(label, value)


# =========================================================
# PLOTLY STYLE HELPER
# =========================================================
def style_chart(fig, height=170):

    fig.update_layout(
        template="plotly_dark",
        height=height,
        autosize=True,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(36,38,41,0)",
        font=dict(
            family="Arial, sans-serif",
            color=FONT,
            size=9
        ),
        title=dict(
            font=dict(
                color="#F5C477",
                size=12
            ),
            x=0.03,
            y=0.96
        ),
        margin=dict(
            l=6,
            r=6,
            t=29,
            b=16
        ),
        legend=dict(
            font=dict(
                size=8,
                color=FONT
            ),
            orientation="h",
            y=-0.18
        ),
        hoverlabel=dict(
            bgcolor=HEADER,
            font_color="#FFF9F0"
        )
    )

    fig.update_xaxes(
        gridcolor="rgba(217,154,67,0.12)",
        zerolinecolor="rgba(217,154,67,0.20)",
        tickfont=dict(size=8)
    )

    fig.update_yaxes(
        gridcolor="rgba(217,154,67,0.12)",
        zerolinecolor="rgba(217,154,67,0.20)",
        tickfont=dict(size=8)
    )

    return fig


# =========================================================
# CHART DATA PREPARATION
# =========================================================

# 1. Monthly Sales Trend
monthly_sales = filtered_df.resample(
    "MS",
    on="order date (DateOrders)"
)["Sales"].sum().reset_index()


# 2. Total Sales by Market
market_sales = filtered_df.groupby(
    "Market"
)["Sales"].sum().reset_index()

market_sales = market_sales.sort_values(
    "Sales",
    ascending=True
)


# 3. Top 10 Categories by Sales
category_sales = filtered_df.groupby(
    "Category Name"
)["Sales"].sum().nlargest(10).reset_index()


# 4. Top 10 Categories by Profit
category_profit = filtered_df.groupby(
    "Category Name"
)["Order Profit Per Order"].sum().nlargest(10).reset_index()


# 5. Top 10 Profitable Products
product_profit = filtered_df.groupby(
    "Product Name"
)["Order Profit Per Order"].sum().nlargest(10).reset_index()


# 6. Top 5 Loss-Making Products
product_profit_all = filtered_df.groupby(
    "Product Name"
)["Order Profit Per Order"].sum()

loss_products = product_profit_all[
    product_profit_all < 0
].nsmallest(5).reset_index()


# 7. Sales by Customer Segment
segment_sales = filtered_df.groupby(
    "Customer Segment"
)["Sales"].sum().reset_index()


# 8. Delivery Status Distribution
delivery_status = filtered_df[
    "Delivery Status"
].value_counts().reset_index()

delivery_status.columns = [
    "Delivery Status",
    "Count"
]


# =========================================================
# ROW 1: THREE CHARTS
# =========================================================
row1 = st.columns(3, gap="small")


# Chart 1: Monthly Sales Trend
with row1[0]:

    fig_month = px.line(
        monthly_sales,
        x="order date (DateOrders)",
        y="Sales",
        markers=True,
        title="Monthly Sales Trend",
        labels={
            "order date (DateOrders)": "Month",
            "Sales": "Sales ($)"
        },
        color_discrete_sequence=[AMBER]
    )

    fig_month.update_traces(
        line=dict(width=2),
        marker=dict(size=4)
    )

    style_chart(fig_month, 170)

    st.plotly_chart(
        fig_month,
        use_container_width=True,
        config={"displayModeBar": False}
    )


# Chart 2: Total Sales by Market
with row1[1]:

    fig_market = px.bar(
        market_sales,
        x="Sales",
        y="Market",
        orientation="h",
        title="Total Sales by Market",
        text_auto=".2s",
        labels={"Sales": "Sales ($)"},
        color="Sales",
        color_continuous_scale=[
            "#6B4728",
            "#D99A43",
            "#F5A623"
        ]
    )

    fig_market.update_coloraxes(
        showscale=False
    )

    style_chart(fig_market, 170)

    st.plotly_chart(
        fig_market,
        use_container_width=True,
        config={"displayModeBar": False}
    )


# Chart 3: Top 10 Categories by Sales
with row1[2]:

    fig_category = px.bar(
        category_sales.sort_values("Sales"),
        x="Sales",
        y="Category Name",
        orientation="h",
        title="Top 10 Categories by Sales",
        text_auto=".2s",
        labels={"Sales": "Sales ($)"},
        color_discrete_sequence=[AMBER]
    )

    style_chart(fig_category, 170)

    st.plotly_chart(
        fig_category,
        use_container_width=True,
        config={"displayModeBar": False}
    )


# =========================================================
# ROW 2: THREE CHARTS
# =========================================================
row2 = st.columns(3, gap="small")


# Chart 4: Top 10 Categories by Profit
with row2[0]:

    fig_profit_category = px.bar(
        category_profit.sort_values("Order Profit Per Order"),
        x="Order Profit Per Order",
        y="Category Name",
        orientation="h",
        title="Top 10 Categories by Profit",
        text_auto=".2s",
        labels={"Order Profit Per Order": "Profit ($)"},
        color_discrete_sequence=["#D99A43"]
    )

    style_chart(fig_profit_category, 170)

    st.plotly_chart(
        fig_profit_category,
        use_container_width=True,
        config={"displayModeBar": False}
    )


# Chart 5: Top 10 Profitable Products
with row2[1]:

    fig_profit_products = px.bar(
        product_profit.sort_values("Order Profit Per Order"),
        x="Order Profit Per Order",
        y="Product Name",
        orientation="h",
        title="Top 10 Profitable Products",
        text_auto=".2s",
        labels={"Order Profit Per Order": "Profit ($)"},
        color_discrete_sequence=[AMBER]
    )

    style_chart(fig_profit_products, 170)

    st.plotly_chart(
        fig_profit_products,
        use_container_width=True,
        config={"displayModeBar": False}
    )


# Chart 6: Top 5 Loss-Making Products
with row2[2]:

    fig_loss = px.bar(
        loss_products.sort_values("Order Profit Per Order"),
        x="Order Profit Per Order",
        y="Product Name",
        orientation="h",
        title="Top 5 Loss-Making Products",
        labels={"Order Profit Per Order": "Loss ($)"},
        color_discrete_sequence=["#C88742"]
    )

    style_chart(fig_loss, 170)

    st.plotly_chart(
        fig_loss,
        use_container_width=True,
        config={"displayModeBar": False}
    )


# =========================================================
# ROW 3: TWO DONUT CHARTS
# =========================================================
row3 = st.columns(2, gap="small")


# Chart 7: Sales by Customer Segment
with row3[0]:

    fig_segment = px.pie(
        segment_sales,
        names="Customer Segment",
        values="Sales",
        hole=0.58,
        title="Sales by Customer Segment",
        color_discrete_sequence=[
            "#F5A623",
            "#D99A43",
            "#8C5524"
        ]
    )

    fig_segment.update_traces(
        textposition="inside",
        textinfo="percent",
        textfont_size=9
    )

    style_chart(fig_segment, 160)

    st.plotly_chart(
        fig_segment,
        use_container_width=True,
        config={"displayModeBar": False}
    )


# Chart 8: Delivery Status Distribution
with row3[1]:

    fig_delivery = px.pie(
        delivery_status,
        names="Delivery Status",
        values="Count",
        hole=0.58,
        title="Delivery Status Distribution",
        color_discrete_sequence=[
            "#F5A623",
            "#D99A43",
            "#8C5524",
            "#6D6255"
        ]
    )

    fig_delivery.update_traces(
        textposition="inside",
        textinfo="percent",
        textfont_size=9
    )

    style_chart(fig_delivery, 160)

    st.plotly_chart(
        fig_delivery,
        use_container_width=True,
        config={"displayModeBar": False}
    )


# =========================================================
# FOOTER
# =========================================================
st.markdown(
    "<div style='text-align:center;color:#A9957B;"
    "font-size:10px;padding:1px 0 0 0;'>"
    "SUPPLY CHAIN ANALYTICS • Interactive filtered view"
    "</div>",
    unsafe_allow_html=True
)
