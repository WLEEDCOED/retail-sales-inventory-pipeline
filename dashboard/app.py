import pandas as pd
import streamlit as st
import plotly.express as px
from pathlib import Path


PROCESSED_DATA_PATH = Path("data/processed")


st.set_page_config(
    page_title="Retail Sales & Inventory Dashboard",
    layout="wide"
)


@st.cache_data
def load_data():
    fact_sales = pd.read_csv(PROCESSED_DATA_PATH / "fact_sales.csv")
    fact_inventory = pd.read_csv(PROCESSED_DATA_PATH / "fact_inventory.csv")
    dim_product = pd.read_csv(PROCESSED_DATA_PATH / "dim_product.csv")
    dim_store = pd.read_csv(PROCESSED_DATA_PATH / "dim_store.csv")
    dim_date = pd.read_csv(PROCESSED_DATA_PATH / "dim_date.csv")

    fact_sales["Date"] = pd.to_datetime(fact_sales["Date"])
    dim_date["Date"] = pd.to_datetime(dim_date["Date"])

    return fact_sales, fact_inventory, dim_product, dim_store, dim_date


fact_sales, fact_inventory, dim_product, dim_store, dim_date = load_data()

sales_full = (
    fact_sales
    .merge(dim_product, on="Product_ID", how="left", suffixes=("", "_product"))
    .merge(dim_store, on="Store_ID", how="left")
    .merge(dim_date, on="Date", how="left")
)

inventory_full = (
    fact_inventory
    .merge(dim_product, on="Product_ID", how="left", suffixes=("", "_product"))
    .merge(dim_store, on="Store_ID", how="left")
)


st.title("📊 Retail Sales & Inventory Dashboard")
st.write("End-to-end data engineering project dashboard using processed retail sales and inventory data.")


# Sidebar filters
st.sidebar.header("Filters")

cities = sorted(sales_full["Store_City"].dropna().unique())
selected_cities = st.sidebar.multiselect(
    "Select Store City",
    options=cities,
    default=cities
)

categories = sorted(sales_full["Product_Category"].dropna().unique())
selected_categories = st.sidebar.multiselect(
    "Select Product Category",
    options=categories,
    default=categories
)

filtered_sales = sales_full[
    (sales_full["Store_City"].isin(selected_cities)) &
    (sales_full["Product_Category"].isin(selected_categories))
]

filtered_inventory = inventory_full[
    (inventory_full["Store_City"].isin(selected_cities)) &
    (inventory_full["Product_Category"].isin(selected_categories))
]


# KPI section
total_revenue = filtered_sales["Revenue"].sum()
total_profit = filtered_sales["Profit"].sum()
total_units = filtered_sales["Units"].sum()
out_of_stock = (filtered_inventory["Stock_On_Hand"] == 0).sum()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Revenue", f"${total_revenue:,.2f}")
col2.metric("Total Profit", f"${total_profit:,.2f}")
col3.metric("Units Sold", f"{total_units:,.0f}")
col4.metric("Out of Stock Records", f"{out_of_stock:,}")


st.divider()


# Monthly revenue trend
monthly_sales = (
    filtered_sales
    .groupby(["year", "month", "month_name"], as_index=False)
    .agg(
        total_revenue=("Revenue", "sum"),
        total_profit=("Profit", "sum")
    )
    .sort_values(["year", "month"])
)

fig_monthly = px.line(
    monthly_sales,
    x="month_name",
    y="total_revenue",
    markers=True,
    title="Monthly Revenue Trend"
)

st.plotly_chart(fig_monthly, use_container_width=True)


# Two charts side by side
col_left, col_right = st.columns(2)

top_products = (
    filtered_sales
    .groupby("Product_Name", as_index=False)
    .agg(total_revenue=("Revenue", "sum"))
    .sort_values("total_revenue", ascending=False)
    .head(10)
)

fig_products = px.bar(
    top_products,
    x="total_revenue",
    y="Product_Name",
    orientation="h",
    title="Top 10 Products by Revenue"
)

col_left.plotly_chart(fig_products, use_container_width=True)


category_sales = (
    filtered_sales
    .groupby("Product_Category", as_index=False)
    .agg(total_revenue=("Revenue", "sum"))
    .sort_values("total_revenue", ascending=False)
)

fig_category = px.pie(
    category_sales,
    names="Product_Category",
    values="total_revenue",
    title="Revenue by Product Category"
)

col_right.plotly_chart(fig_category, use_container_width=True)


# Store performance
store_performance = (
    filtered_sales
    .groupby(["Store_Name", "Store_City"], as_index=False)
    .agg(
        total_revenue=("Revenue", "sum"),
        total_profit=("Profit", "sum"),
        total_units=("Units", "sum")
    )
    .sort_values("total_revenue", ascending=False)
    .head(10)
)

fig_stores = px.bar(
    store_performance,
    x="Store_Name",
    y="total_revenue",
    color="Store_City",
    title="Top 10 Stores by Revenue"
)

st.plotly_chart(fig_stores, use_container_width=True)


# Inventory section
st.subheader("Inventory Insights")

inventory_summary = (
    filtered_inventory
    .groupby(["Store_Name", "Store_City"], as_index=False)
    .agg(
        total_stock=("Stock_On_Hand", "sum"),
        inventory_retail_value=("Inventory_Retail_Value", "sum")
    )
    .sort_values("inventory_retail_value", ascending=False)
)

fig_inventory = px.bar(
    inventory_summary.head(10),
    x="Store_Name",
    y="inventory_retail_value",
    color="Store_City",
    title="Top 10 Stores by Inventory Retail Value"
)

st.plotly_chart(fig_inventory, use_container_width=True)


low_stock = filtered_inventory[filtered_inventory["Stock_On_Hand"] <= 5][
    [
        "Store_Name",
        "Store_City",
        "Product_Name",
        "Product_Category",
        "Stock_On_Hand"
    ]
].sort_values("Stock_On_Hand")

st.subheader("Low Stock Products")
st.dataframe(low_stock.head(100), use_container_width=True)