import pandas as pd
from pathlib import Path
from sqlalchemy import create_engine, text


# Paths
PROCESSED_DATA_PATH = Path("data/processed")

# PostgreSQL connection settings
DB_USER = "postgres"
DB_PASSWORD = "1234"
DB_HOST = "localhost"
DB_PORT = "5432"
DB_NAME = "retail_dw"

DATABASE_URL = (
    f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)


def load_csv(file_name):
    """
    Load a processed CSV file from the data/processed folder.
    """
    return pd.read_csv(PROCESSED_DATA_PATH / file_name)


def clean_column_names(df):
    """
    Convert column names to lowercase to match PostgreSQL table columns.
    Example: Product_ID -> product_id
    """
    df.columns = df.columns.str.strip().str.lower()
    return df


def main():
    print("Connecting to PostgreSQL...")
    engine = create_engine(DATABASE_URL)

    print("Reading SQL schema...")
    with open("sql/create_tables.sql", "r", encoding="utf-8") as file:
        create_tables_sql = file.read()

    print("Creating database tables...")
    with engine.begin() as connection:
        connection.execute(text(create_tables_sql))

    print("Loading processed CSV files...")

    dim_product = clean_column_names(load_csv("dim_product.csv"))
    dim_store = clean_column_names(load_csv("dim_store.csv"))
    dim_date = clean_column_names(load_csv("dim_date.csv"))
    fact_sales = clean_column_names(load_csv("fact_sales.csv"))
    fact_inventory = clean_column_names(load_csv("fact_inventory.csv"))

    print("Converting date columns...")

    dim_date["date"] = pd.to_datetime(dim_date["date"]).dt.date
    dim_store["store_open_date"] = pd.to_datetime(dim_store["store_open_date"]).dt.date
    fact_sales["date"] = pd.to_datetime(fact_sales["date"]).dt.date

    print("Inserting dimension tables...")

    dim_product.to_sql(
        "dim_product",
        engine,
        if_exists="append",
        index=False
    )

    dim_store.to_sql(
        "dim_store",
        engine,
        if_exists="append",
        index=False
    )

    dim_date.to_sql(
        "dim_date",
        engine,
        if_exists="append",
        index=False
    )

    print("Inserting fact tables...")

    fact_sales.to_sql(
        "fact_sales",
        engine,
        if_exists="append",
        index=False,
        chunksize=10000
    )

    fact_inventory.to_sql(
        "fact_inventory",
        engine,
        if_exists="append",
        index=False
    )

    print("✅ Data loaded to PostgreSQL successfully.")


if __name__ == "__main__":
    main()