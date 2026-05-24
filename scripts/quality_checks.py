import pandas as pd
from pathlib import Path


PROCESSED_DATA_PATH = Path("data/processed")


def check_not_empty(df, table_name):
    if df.empty:
        raise ValueError(f"{table_name} is empty")
    print(f"✅ {table_name} is not empty: {len(df)} rows")


def check_missing_values(df, table_name):
    missing = df.isnull().sum()
    missing = missing[missing > 0]

    if not missing.empty:
        raise ValueError(f"{table_name} has missing values:\n{missing}")

    print(f"✅ {table_name}: No missing values")


def check_unique_key(df, key_column, table_name):
    duplicate_count = df[key_column].duplicated().sum()

    if duplicate_count > 0:
        raise ValueError(
            f"{table_name}: {duplicate_count} duplicate values in {key_column}"
        )

    print(f"✅ {table_name}: {key_column} is unique")


def check_no_negative_values(df, columns, table_name):
    for column in columns:
        negative_count = (df[column] < 0).sum()

        if negative_count > 0:
            raise ValueError(
                f"{table_name}: {negative_count} negative values in {column}"
            )

        print(f"✅ {table_name}: No negative values in {column}")


def check_foreign_key(fact_df, fact_column, dim_df, dim_column, relationship_name):
    missing_keys = set(fact_df[fact_column]) - set(dim_df[dim_column])

    if len(missing_keys) > 0:
        raise ValueError(
            f"{relationship_name}: {len(missing_keys)} missing keys found"
        )

    print(f"✅ {relationship_name}: All keys matched")


def main():
    fact_sales = pd.read_csv(PROCESSED_DATA_PATH / "fact_sales.csv")
    fact_inventory = pd.read_csv(PROCESSED_DATA_PATH / "fact_inventory.csv")
    dim_product = pd.read_csv(PROCESSED_DATA_PATH / "dim_product.csv")
    dim_store = pd.read_csv(PROCESSED_DATA_PATH / "dim_store.csv")
    dim_date = pd.read_csv(PROCESSED_DATA_PATH / "dim_date.csv")

    fact_sales["Date"] = pd.to_datetime(fact_sales["Date"])
    dim_date["Date"] = pd.to_datetime(dim_date["Date"])

    tables = {
        "fact_sales": fact_sales,
        "fact_inventory": fact_inventory,
        "dim_product": dim_product,
        "dim_store": dim_store,
        "dim_date": dim_date,
    }

    print("\nRunning Data Quality Checks...\n")

    for table_name, df in tables.items():
        check_not_empty(df, table_name)
        check_missing_values(df, table_name)

    check_unique_key(fact_sales, "Sale_ID", "fact_sales")
    check_unique_key(dim_product, "Product_ID", "dim_product")
    check_unique_key(dim_store, "Store_ID", "dim_store")
    check_unique_key(dim_date, "Date", "dim_date")

    check_no_negative_values(
        fact_sales,
        ["Units", "Product_Cost", "Product_Price", "Revenue", "Cost", "Profit"],
        "fact_sales",
    )

    check_no_negative_values(
        fact_inventory,
        [
            "Stock_On_Hand",
            "Product_Cost",
            "Product_Price",
            "Inventory_Cost_Value",
            "Inventory_Retail_Value",
        ],
        "fact_inventory",
    )

    check_foreign_key(
        fact_sales,
        "Product_ID",
        dim_product,
        "Product_ID",
        "fact_sales.Product_ID → dim_product.Product_ID",
    )

    check_foreign_key(
        fact_sales,
        "Store_ID",
        dim_store,
        "Store_ID",
        "fact_sales.Store_ID → dim_store.Store_ID",
    )

    check_foreign_key(
        fact_sales,
        "Date",
        dim_date,
        "Date",
        "fact_sales.Date → dim_date.Date",
    )

    check_foreign_key(
        fact_inventory,
        "Product_ID",
        dim_product,
        "Product_ID",
        "fact_inventory.Product_ID → dim_product.Product_ID",
    )

    check_foreign_key(
        fact_inventory,
        "Store_ID",
        dim_store,
        "Store_ID",
        "fact_inventory.Store_ID → dim_store.Store_ID",
    )

    out_of_stock_count = (fact_inventory["Stock_On_Hand"] == 0).sum()
    print(f"\nOut of stock records: {out_of_stock_count}")

    print("\n✅ All data quality checks passed successfully.")


if __name__ == "__main__":
    main()