# Retail BI Dashboard & Analysis

## Project Overview
This project analyzes a retail business dataset to provide actionable insights into sales, revenue, customer behavior, and product performance. Using **Python**, **Pandas**, **SQLAlchemy**, and **Matplotlib**, the project connects to a **MySQL** database (`retail_bi`) and performs ETL, KPI calculation, and visualizations.

---

## Features
- Connects to MySQL and fetches tables:
  - `customers` – customer information
  - `products` – product catalog
  - `orders` – order details
  - `order_items` – individual items in orders
  - `payments` – payment transactions
- Performs data merging and cleaning for analytics.
- Calculates key business metrics:
  - Revenue (for shipped & delivered orders)
  - Top 5 products by sales
  - Revenue per product category
  - Average Order Value (AOV)
  - Unique customers & Customer Purchase Frequency (CPF)
- Visualizations:
  - Bar chart for top products
  - Pie chart for revenue per category
  - Scatter plot for customer order frequency
  - Category-wise sales comparison
- Profit margin simulation (assumes 20% profit) per category.
- Outputs key KPIs and summaries for decision-making.

---

## Technologies Used
- **Python 3.x**
- **Pandas** for data manipulation
- **Matplotlib** for visualizations
- **SQLAlchemy** & **PyMySQL** for database connection
- **MySQL Workbench** as database server

---

## Getting Started

### 1. Clone the Repository
```bash
git clone https://github.com/AbdulSamad502/Retail-BI-Analysis.git
cd Retail-BI-Analysis

#Install Dependencies
pip install pandas matplotlib sqlalchemy pymysql

# Configure Database Connection
Update the connection string in main.py:
from sqlalchemy import create_engine
conn = create_engine("mysql+pymysql://root:<Pass>@localhost:3306/retail_bi")

#Run the Analysis
python main.py

# Key Metrics & Insights
Revenue – total revenue for shipped & delivered orders.
Average Order Value (AOV) – average amount spent per order.
Unique Customers – total number of distinct customers.
Customer Purchase Frequency (CPF) – average number of orders per customer.
Top Products & Categories – identify best-selling items.
Profit Simulation – estimated profit per product category (assumes 20% margin).

# Visualizations
Bar chart: Top 5 products by sales.
Pie chart: Revenue distribution per category.
Scatter plot: Orders per customer.
Bar chart: Category-wise sales comparison with labels.

# Author
Abdul Samad
Email:-samad784600@gmail.com
GitHub:- https://github.com/AbdulSamad502