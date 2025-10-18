# main.py

import pandas as pd
import matplotlib.pyplot as plt
from sqlalchemy import create_engine

# Display settings
pd.set_option("display.max_columns", None)
pd.set_option("display.max_rows", None)
pd.set_option("display.max_colwidth", None)

# ------------------ PHASE 1 & 2: CONNECT TO DATABASE ------------------

# Connect to MySQL
conn = create_engine("mysql+pymysql://root:samad1234@localhost:3306/retail_bi")

# Load tables
df_customers = pd.read_sql("SELECT * FROM customers;", conn)
df_products  = pd.read_sql("SELECT * FROM products;", conn)
df_orders    = pd.read_sql("SELECT * FROM orders;", conn)
df_orderitems = pd.read_sql("SELECT * FROM order_items;", conn)
df_payments  = pd.read_sql("SELECT * FROM payments;", conn)

# ------------------ PHASE 3: DATA MERGE & METRICS ------------------

# Merge all tables
df = (
    df_orders
    .merge(df_payments, how="inner", on="order_id")
    .merge(df_orderitems, how="inner", on="order_id")
    .merge(df_products, how="inner", on="product_id")
)

# Revenue (only shipped & delivered)
revenue = df.query("status in ['delivered', 'shipped']")["amount"].sum()

# Top 5 products
top_products = df.groupby("product_name")["amount"].sum().sort_values(ascending=False).head(5)

# Revenue per category
rev_per_cat = df.groupby("category")["amount"].sum().sort_values(ascending=False)

# Average Order Value (AOV)
aov = revenue / df["order_id"].nunique()

# Unique Customers
uniq_cust = df_customers["customer_id"].nunique()

# Customer Purchase Frequency (CPF)
cpf = df["order_id"].nunique() / uniq_cust

# ------------------ PHASE 4: VISUALIZATIONS ------------------

# Top 5 products (Bar Chart)
plt.bar(top_products.index, top_products.values, color="green")
plt.xlabel("Product Name")
plt.ylabel("Total Sales Amount")
plt.title("Top 5 Products by Sales")
plt.show()

# Revenue per category (Pie Chart)
plt.pie(rev_per_cat.values, labels=rev_per_cat.index, autopct="%1.1f%%", shadow=True)
plt.title("Revenue per Category")
plt.show()

# Orders per customer (Scatter Plot)
orders_per_customer = df.groupby("customer_id").agg(order_count=("order_id", "count"))
plt.scatter(orders_per_customer.index, orders_per_customer["order_count"])
plt.xlabel("Customer ID")
plt.ylabel("Order Count")
plt.title("Customer Order Frequency")
plt.grid(True)
plt.show()

# Category comparison (Bar Chart with labels)
cat_amount = df.groupby("category")["amount"].sum()
plt.bar(cat_amount.index, cat_amount.values)
plt.xlabel("Category")
plt.ylabel("Sales Amount")
plt.title("Category Comparison")
for i in range(len(cat_amount)):
    plt.text(i, cat_amount.values[i], str(cat_amount.values[i]), ha="center", va="bottom")
plt.show()

# ------------------ PHASE 5: INSIGHTS ------------------

# Total Spend per Customer
total_spend = df.groupby("customer_id").agg(spend=("amount", "sum"))
print("Customer Spend:\n", total_spend.head())

# Profit Margin Simulation (Assume 20% margin)
df["profit"] = df["amount"] * 0.20
profit_per_cat = df.groupby("category")["profit"].sum()
print("\nProfit per Category:\n", profit_per_cat)

# Print key KPIs
print("\n📊 Key Metrics")
print("Revenue:", revenue)
print("Average Order Value (AOV):", round(aov, 2))
print("Unique Customers:", uniq_cust)
print("Customer Purchase Frequency (CPF):", round(cpf, 2))
