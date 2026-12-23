
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Page configuration
st.set_page_config(
    page_title="Sales Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

# Load dataset
df = pd.read_csv("data/cleaned_sales.csv")
df.columns = df.columns.str.strip()

# Interactive Sidebar Filters
st.sidebar.header("Dashboard Filters")

region = st.sidebar.multiselect(
    "Select Region",
    options=sorted(df["Region"].unique()),
    default=sorted(df["Region"].unique())
)

category = st.sidebar.multiselect(
    "Select Category",
    options=sorted(df["Category"].unique()),
    default=sorted(df["Category"].unique())
)

segment = st.sidebar.multiselect(
    "Select Customer Segment",
    options=sorted(df["Segment"].unique()),
    default=sorted(df["Segment"].unique())
)

# Filter the dataset
df = df[
    (df["Region"].isin(region)) &
    (df["Category"].isin(category)) &
    (df["Segment"].isin(segment))
]

if df.empty:
    st.warning("Please select filters with available data.")
    st.stop()

# Dashboard title
st.title("📊 Sales Analytics Dashboard")
st.write("Superstore Sales Performance Analysis")

st.divider()

# Calculate KPIs
total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_orders = df["Order ID"].nunique()
total_quantity = df["Quantity"].sum()

profit_margin = (total_profit / total_sales) * 100 if total_sales else 0

average_order_value = total_sales / total_orders if total_orders else 0

# KPI display
col1, col2, col3 = st.columns(3)

col1.metric("Total Sales", f"${total_sales:,.2f}")
col2.metric("Total Profit", f"${total_profit:,.2f}")
col3.metric("Total Orders", f"{total_orders:,}")

col4, col5, col6 = st.columns(3)

col4.metric("Total Quantity", f"{total_quantity:,}")
col5.metric("Profit Margin", f"{profit_margin:.2f}%")
col6.metric("Average Order Value", f"${average_order_value:,.2f}")



st.divider()

# Sales Performance Charts

st.header("Sales Performance Analysis")

chart1, chart2 = st.columns(2)

with chart1:
    st.subheader("Sales by Category")

    category_sales = df.groupby("Category")["Sales"].sum()

    fig, ax = plt.subplots(figsize=(6, 4))

    category_sales.plot(
        kind="bar",
        color="steelblue",
        ax=ax
    )

    ax.set_ylabel("Total Sales")
    plt.xticks(rotation=0)
    plt.tight_layout()

    st.pyplot(fig)
    plt.close(fig)

with chart2:
    st.subheader("Sales by Region")

    region_sales = df.groupby("Region")["Sales"].sum()

    fig, ax = plt.subplots(figsize=(6, 4))

    region_sales.plot(
        kind="bar",
        color="seagreen",
        ax=ax
    )

    ax.set_ylabel("Total Sales")
    plt.xticks(rotation=0)
    plt.tight_layout()

    st.pyplot(fig)
    plt.close(fig)


# PROFIT PERFORMANCE ANALYSIS

st.header("Profit Performance Analysis")

profit_col1, profit_col2 = st.columns(2)

with profit_col1:
    st.subheader("Profit by Category")

    category_profit = df.groupby("Category")["Profit"].sum()

    fig, ax = plt.subplots(figsize=(6, 4))

    category_profit.plot(
        kind="bar",
        color="cornflowerblue",
        ax=ax
    )

    ax.set_ylabel("Total Profit")
    ax.set_xlabel("Category")
    plt.xticks(rotation=20)
    plt.tight_layout()

    st.pyplot(fig)
    plt.close(fig)


with profit_col2:
    st.subheader("Profit by Region")

    region_profit = df.groupby("Region")["Profit"].sum()

    fig, ax = plt.subplots(figsize=(6, 4))

    region_profit.plot(
        kind="bar",
        color="seagreen",
        ax=ax
    )

    ax.set_ylabel("Total Profit")
    ax.set_xlabel("Region")
    plt.xticks(rotation=0)
    plt.tight_layout()

    st.pyplot(fig)
    plt.close(fig)


# MONTHLY SALES TREND ANALYSIS

st.header("Monthly Sales Trend Analysis")

# Convert Order Date into datetime
df["Order Date"] = pd.to_datetime(df["Order Date"])

# Group sales by month
monthly_sales = (
    df.set_index("Order Date")
    .resample("ME")["Sales"]
    .sum()
)


# TOP 10 PRODUCTS ANALYSIS

st.header("Top 10 Products Analysis")

top_products = (
    df.groupby("Product Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

fig, ax = plt.subplots(figsize=(12, 6))

top_products.sort_values().plot(
    kind="barh",
    color="teal",
    ax=ax
)

ax.set_title("Top 10 Products by Sales")
ax.set_xlabel("Total Sales")
ax.set_ylabel("Product Name")

plt.tight_layout()

st.pyplot(fig)
plt.close(fig)


# Create chart
fig, ax = plt.subplots(figsize=(12, 5))

monthly_sales.plot(
    kind="line",
    marker="o",
    color="royalblue",
    linewidth=2,
    ax=ax
)

ax.set_title("Monthly Sales Trend")
ax.set_xlabel("Month")
ax.set_ylabel("Total Sales")

ax.grid(True, alpha=0.3)

plt.xticks(rotation=45)
plt.tight_layout()

st.pyplot(fig)
plt.close(fig)



# Profit analysis
st.subheader("Profit by Category")

category_profit = df.groupby("Category")["Profit"].sum()

fig, ax = plt.subplots()
category_profit.plot(kind="bar", ax=ax)
ax.set_xlabel("Category")
ax.set_ylabel("Profit")
ax.set_title("Category-wise Profit")

st.pyplot(fig)
plt.close(fig)

# Segment analysis
st.subheader("Customer Segment Analysis")

segment_sales = df.groupby("Segment")["Sales"].sum()

fig, ax = plt.subplots()
segment_sales.plot(kind="pie", autopct="%1.1f%%", ax=ax)
ax.set_ylabel("")
ax.set_title("Sales by Customer Segment")

st.pyplot(fig)
plt.close(fig)

# Dataset preview
st.subheader("Dataset Preview")
st.dataframe(df.head(10))

st.success("Sales Analytics Dashboard Loaded Successfully!")

