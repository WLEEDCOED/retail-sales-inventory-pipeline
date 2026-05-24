# Retail Sales & Inventory Data Pipeline

An end-to-end **Data Engineering** project that processes retail sales and inventory data, transforms raw CSV files into analytics-ready tables, validates data quality, loads the data into a **PostgreSQL Data Warehouse**, and visualizes insights using an interactive **Streamlit dashboard**.

---

## Project Overview

This project simulates a real-world retail data engineering workflow.

The pipeline starts with raw CSV files, performs data cleaning and transformation using Python and Pandas, creates fact and dimension tables using a star schema design, runs automated data quality checks, loads the processed data into PostgreSQL, and provides business insights through SQL queries and a Streamlit dashboard.

This project was built as a data engineering portfolio project to demonstrate practical skills in data ingestion, transformation, data modeling, data quality validation, database loading, SQL analytics, and dashboard development.

---

## Business Problem

Retail companies often store sales, product, store, and inventory data across different files or systems. Without a structured data pipeline, it becomes difficult to answer important business questions such as:

* Which products generate the most revenue?
* Which stores perform best?
* What is the monthly sales trend?
* Which products are out of stock?
* What is the total inventory value?
* Are the sales and inventory records clean and reliable?

This project solves that problem by building a structured data pipeline and analytics layer.

---

## Dataset

The project uses the **Maven Toys Sales & Inventory dataset**, which includes retail sales and inventory data.

### Raw Data Files

| File                  | Description                              |
| --------------------- | ---------------------------------------- |
| `sales.csv`           | Sales transaction records                |
| `products.csv`        | Product details including cost and price |
| `stores.csv`          | Store information                        |
| `inventory.csv`       | Stock levels by store and product        |
| `calendar.csv`        | Calendar date table                      |
| `data_dictionary.csv` | Dataset field descriptions               |

---

## Project Architecture

```text
                ┌────────────────────┐
                │   Raw CSV Files     │
                │ sales, products,    │
                │ stores, inventory   │
                └─────────┬──────────┘
                          │
                          ▼
                ┌────────────────────┐
                │ Python Transform    │
                │ scripts/transform.py│
                └─────────┬──────────┘
                          │
                          ▼
                ┌────────────────────┐
                │ Processed Tables    │
                │ fact & dimensions   │
                └─────────┬──────────┘
                          │
                          ▼
                ┌────────────────────┐
                │ Data Quality Checks │
                │ quality_checks.py   │
                └─────────┬──────────┘
                          │
                          ▼
                ┌────────────────────┐
                │ PostgreSQL DW       │
                │ Star Schema         │
                └─────────┬──────────┘
                          │
                          ▼
                ┌────────────────────┐
                │ Business Queries    │
                │ Analytics Layer     │
                └─────────┬──────────┘
                          │
                          ▼
                ┌────────────────────┐
                │ Streamlit Dashboard │
                │ Visualization Layer │
                └────────────────────┘
```

---

## Project Structure

```text
retail-sales-inventory-pipeline/
│
├── dashboard/
│   ├── app.py
│   └── dashboard_screenshot.png
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│   └── 02_Cleaning_Data.ipynb
│
├── scripts/
│   ├── transform.py
│   ├── quality_checks.py
│   ├── load_to_postgres.py
│   └── run_pipeline.py
│
├── sql/
│   ├── create_tables.sql
│   └── business_queries.sql
│
├── .gitignore
├── requirements.txt
└── README.md
```

---

## Data Warehouse Design

The project uses a **star schema** design with fact and dimension tables.

```text
                  dim_product
                      │
                      │
dim_date ─────── fact_sales ─────── dim_store


                  dim_product
                      │
                      │
                fact_inventory ───── dim_store
```

### Fact Tables

| Table            | Description                                               |
| ---------------- | --------------------------------------------------------- |
| `fact_sales`     | Sales transactions with revenue, cost, and profit         |
| `fact_inventory` | Inventory levels and inventory value by store and product |

### Dimension Tables

| Table         | Description         |
| ------------- | ------------------- |
| `dim_product` | Product information |
| `dim_store`   | Store information   |
| `dim_date`    | Calendar attributes |

---

## Processed Tables

### `fact_sales`

Created from `sales.csv` and enriched with product cost and price.

Calculated columns:

* `revenue = units × product_price`
* `cost = units × product_cost`
* `profit = revenue - cost`

Columns:

```text
sale_id
date
store_id
product_id
units
product_cost
product_price
revenue
cost
profit
```

---

### `fact_inventory`

Created from `inventory.csv` and enriched with product cost and price.

Calculated columns:

* `inventory_cost_value = stock_on_hand × product_cost`
* `inventory_retail_value = stock_on_hand × product_price`

Columns:

```text
store_id
product_id
stock_on_hand
product_cost
product_price
inventory_cost_value
inventory_retail_value
```

---

### `dim_product`

Columns:

```text
product_id
product_name
product_category
product_cost
product_price
```

---

### `dim_store`

Columns:

```text
store_id
store_name
store_city
store_location
store_open_date
```

---

### `dim_date`

Columns:

```text
date
year
month
day
day_name
quarter
month_name
```

---

## Data Quality Checks

The project includes automated data quality validation using `scripts/quality_checks.py`.

The checks include:

* Checking that tables are not empty
* Checking missing values
* Checking duplicate primary keys
* Checking negative numeric values
* Checking foreign key consistency
* Identifying out-of-stock records

### Data Quality Results

```text
fact_sales: 829,262 rows
fact_inventory: 1,593 rows
dim_product: 35 rows
dim_store: 50 rows
dim_date: 638 rows
Out-of-stock records: 77
```

---

## PostgreSQL Data Warehouse

The project loads processed data into PostgreSQL using SQLAlchemy.

### SQL Files

| File                   | Purpose                             |
| ---------------------- | ----------------------------------- |
| `create_tables.sql`    | Creates PostgreSQL warehouse tables |
| `business_queries.sql` | Contains analytical SQL queries     |

### Database Name

```text
retail_dw
```

### Tables Created

```text
dim_product
dim_store
dim_date
fact_sales
fact_inventory
```

---

## Business Questions Answered

The project includes SQL queries and dashboard visuals to answer:

1. What is the total revenue, cost, and profit?
2. What is the overall profit margin?
3. What are the top 10 products by revenue?
4. Which stores generate the highest revenue?
5. What is the monthly revenue trend?
6. Which product categories generate the most revenue?
7. Which products are out of stock?
8. What is the inventory value by store?
9. Which products have low stock?
10. Which stores need inventory attention?

---

## Dashboard

The project includes an interactive dashboard built with **Streamlit** and **Plotly**.

### Dashboard Features

* Total revenue KPI
* Total profit KPI
* Units sold KPI
* Out-of-stock records KPI
* Monthly revenue trend
* Top products by revenue
* Revenue by product category
* Store performance analysis
* Inventory value by store
* Low stock product table
* City and product category filters

### Dashboard Preview
<img width="1888" height="856" alt="Screenshot 2026-05-24 055144" src="https://github.com/user-attachments/assets/5528dcc0-3110-41ba-8c60-66ad3cf145fe" />


---

## Tech Stack

* Python
* Pandas
* PostgreSQL
* SQLAlchemy
* psycopg2
* SQL
* Streamlit
* Plotly
* Jupyter Notebook
* Git
* GitHub

---

## How to Run the Project

### 1. Clone the Repository

```bash
git clone https://github.com/WLEEDCOED/retail-sales-inventory-pipeline.git
cd retail-sales-inventory-pipeline
```

---

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Add Raw Data

Place the raw CSV files inside:

```text
data/raw/
```

Expected files:

```text
calendar.csv
inventory.csv
products.csv
sales.csv
stores.csv
data_dictionary.csv
```

---

### 5. Run Data Transformation

```bash
python scripts/transform.py
```

This creates processed analytics tables inside:

```text
data/processed/
```

---

### 6. Run Data Quality Checks

```bash
python scripts/quality_checks.py
```

Expected output:

```text
All data quality checks passed successfully.
```

---

### 7. Load Data to PostgreSQL

Create a PostgreSQL database named:

```text
retail_dw
```

Then run:

```bash
python scripts/load_to_postgres.py
```

---

### 8. Run the Full Pipeline

```bash
python scripts/run_pipeline.py
```

This command runs:

```text
1. Data transformation
2. Data quality checks
3. PostgreSQL loading
```

---

### 9. Run the Dashboard

```bash
python -m streamlit run dashboard/app.py
```

Then open the local Streamlit URL in your browser.

---

## Key Project Outputs

This project produces:

* Cleaned analytics-ready CSV files
* Fact and dimension tables
* PostgreSQL data warehouse tables
* Automated data quality validation
* Business SQL queries
* Interactive Streamlit dashboard
* GitHub-ready data engineering project structure

---

## Sample SQL Queries

### Total Revenue, Cost, and Profit

```sql
SELECT
    ROUND(SUM(revenue), 2) AS total_revenue,
    ROUND(SUM(cost), 2) AS total_cost,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND((SUM(profit) / SUM(revenue)) * 100, 2) AS profit_margin_percentage
FROM fact_sales;
```

---

### Top 10 Products by Revenue

```sql
SELECT
    p.product_name,
    p.product_category,
    SUM(f.units) AS total_units_sold,
    ROUND(SUM(f.revenue), 2) AS total_revenue,
    ROUND(SUM(f.profit), 2) AS total_profit
FROM fact_sales f
JOIN dim_product p
    ON f.product_id = p.product_id
GROUP BY
    p.product_name,
    p.product_category
ORDER BY total_revenue DESC
LIMIT 10;
```

---

### Store Performance by Revenue

```sql
SELECT
    s.store_name,
    s.store_city,
    s.store_location,
    SUM(f.units) AS total_units_sold,
    ROUND(SUM(f.revenue), 2) AS total_revenue,
    ROUND(SUM(f.profit), 2) AS total_profit
FROM fact_sales f
JOIN dim_store s
    ON f.store_id = s.store_id
GROUP BY
    s.store_name,
    s.store_city,
    s.store_location
ORDER BY total_revenue DESC;
```

---

### Monthly Revenue Trend

```sql
SELECT
    d.year,
    d.month,
    d.month_name,
    ROUND(SUM(f.revenue), 2) AS total_revenue,
    ROUND(SUM(f.profit), 2) AS total_profit
FROM fact_sales f
JOIN dim_date d
    ON f.date = d.date
GROUP BY
    d.year,
    d.month,
    d.month_name
ORDER BY
    d.year,
    d.month;
```

---

### Out-of-Stock Products

```sql
SELECT
    s.store_name,
    s.store_city,
    p.product_name,
    p.product_category,
    i.stock_on_hand
FROM fact_inventory i
JOIN dim_store s
    ON i.store_id = s.store_id
JOIN dim_product p
    ON i.product_id = p.product_id
WHERE i.stock_on_hand = 0
ORDER BY
    s.store_name,
    p.product_name;
```

---

## Skills Demonstrated

This project demonstrates:

* Data ingestion from CSV files
* Data cleaning and transformation
* Data modeling using star schema
* Fact and dimension table design
* Data quality validation
* PostgreSQL data warehouse loading
* Analytical SQL query writing
* Dashboard development
* GitHub project organization
* End-to-end data engineering workflow

---

## Future Improvements

Potential future enhancements:

* Add Apache Airflow orchestration
* Add Docker support
* Add dbt transformations
* Deploy the Streamlit dashboard online
* Add automated tests with Pytest
* Add CI/CD using GitHub Actions
* Connect dashboard directly to PostgreSQL
* Add incremental data loading
* Add logging and error handling improvements

---

## Author

**WLEEDCOED**

GitHub: [https://github.com/WLEEDCOED](https://github.com/WLEEDCOED)

---

## Project Status

Completed initial version:

```text
Raw CSV → Transformation → Quality Checks → PostgreSQL Data Warehouse → SQL Analytics → Streamlit Dashboard
```
