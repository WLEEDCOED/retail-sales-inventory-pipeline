import pandas as pd
from pathlib import Path


RAW_DATA_PATH = Path("data/raw")
PROCESSED_DATA_PATH = Path("data/processed")


def load_raw_data():
    sales = pd.read_csv(RAW_DATA_PATH / "sales.csv")
    products = pd.read_csv(RAW_DATA_PATH / "products.csv")
    stores = pd.read_csv(RAW_DATA_PATH / "stores.csv")
    inventory = pd.read_csv(RAW_DATA_PATH / "inventory.csv")
    calendar = pd.read_csv(RAW_DATA_PATH / "calendar.csv")

    return sales, products, stores, inventory, calendar


def clean_products(products):
    products_clean = products.copy()

    products_clean["Product_Cost"] = (
        products_clean["Product_Cost"]
        .str.replace("$", "", regex=False)
        .astype(float)
    )

    products_clean["Product_Price"] = (
        products_clean["Product_Price"]
        .str.replace("$", "", regex=False)
        .astype(float)
    )

    return products_clean


def clean_dates(sales, stores, calendar):
    sales_clean = sales.copy()
    stores_clean = stores.copy()
    dim_date = calendar.copy()

    sales_clean["Date"] = pd.to_datetime(sales_clean["Date"])
    stores_clean["Store_Open_Date"] = pd.to_datetime(stores_clean["Store_Open_Date"])
    dim_date["Date"] = pd.to_datetime(dim_date["Date"])

    dim_date["year"] = dim_date["Date"].dt.year
    dim_date["month"] = dim_date["Date"].dt.month
    dim_date["day"] = dim_date["Date"].dt.day
    dim_date["day_name"] = dim_date["Date"].dt.day_name()
    dim_date["quarter"] = dim_date["Date"].dt.quarter
    dim_date["month_name"] = dim_date["Date"].dt.month_name()

    return sales_clean, stores_clean, dim_date


def build_fact_sales(sales_clean, products_clean):
    fact_sales = sales_clean.merge(
        products_clean[["Product_ID", "Product_Cost", "Product_Price"]],
        on="Product_ID",
        how="left"
    )

    fact_sales["Revenue"] = fact_sales["Units"] * fact_sales["Product_Price"]
    fact_sales["Cost"] = fact_sales["Units"] * fact_sales["Product_Cost"]
    fact_sales["Profit"] = fact_sales["Revenue"] - fact_sales["Cost"]

    return fact_sales[
        [
            "Sale_ID",
            "Date",
            "Store_ID",
            "Product_ID",
            "Units",
            "Product_Cost",
            "Product_Price",
            "Revenue",
            "Cost",
            "Profit"
        ]
    ]


def build_fact_inventory(inventory, products_clean):
    fact_inventory = inventory.merge(
        products_clean[["Product_ID", "Product_Cost", "Product_Price"]],
        on="Product_ID",
        how="left"
    )

    fact_inventory["Inventory_Cost_Value"] = (
        fact_inventory["Stock_On_Hand"] * fact_inventory["Product_Cost"]
    )

    fact_inventory["Inventory_Retail_Value"] = (
        fact_inventory["Stock_On_Hand"] * fact_inventory["Product_Price"]
    )

    return fact_inventory[
        [
            "Store_ID",
            "Product_ID",
            "Stock_On_Hand",
            "Product_Cost",
            "Product_Price",
            "Inventory_Cost_Value",
            "Inventory_Retail_Value"
        ]
    ]


def save_processed_data(fact_sales, fact_inventory, dim_product, dim_store, dim_date):
    PROCESSED_DATA_PATH.mkdir(parents=True, exist_ok=True)

    fact_sales.to_csv(PROCESSED_DATA_PATH / "fact_sales.csv", index=False)
    fact_inventory.to_csv(PROCESSED_DATA_PATH / "fact_inventory.csv", index=False)
    dim_product.to_csv(PROCESSED_DATA_PATH / "dim_product.csv", index=False)
    dim_store.to_csv(PROCESSED_DATA_PATH / "dim_store.csv", index=False)
    dim_date.to_csv(PROCESSED_DATA_PATH / "dim_date.csv", index=False)


def main():
    print("Loading raw data...")
    sales, products, stores, inventory, calendar = load_raw_data()

    print("Cleaning products and dates...")
    products_clean = clean_products(products)
    sales_clean, stores_clean, dim_date = clean_dates(sales, stores, calendar)

    print("Building fact and dimension tables...")
    fact_sales = build_fact_sales(sales_clean, products_clean)
    fact_inventory = build_fact_inventory(inventory, products_clean)

    dim_product = products_clean.copy()
    dim_store = stores_clean.copy()

    print("Saving processed data...")
    save_processed_data(
        fact_sales,
        fact_inventory,
        dim_product,
        dim_store,
        dim_date
    )

    print("✅ Transformation completed successfully.")


if __name__ == "__main__":
    main()