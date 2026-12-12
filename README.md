# Flipkart Product Analytics & Business Intelligence Dashboard

## 1. Project Overview

This project focuses on analyzing Flipkart product data to understand product performance, category distribution, seller performance and stock availability.

The project uses Python, Pandas, Exploratory Data Analysis (EDA), PostgreSQL, SQL, Streamlit and Power BI to process, store and visualize product-related information.

## 2. Project Objectives

- Analyze product ratings and pricing.
- Understand category and subcategory distribution.
- Evaluate seller performance.
- Analyze product stock availability.
- Build an interactive business intelligence dashboard.
- Generate useful insights from product data.

## 3. Technologies Used

- Python
- Pandas
- Exploratory Data Analysis (EDA)
- PostgreSQL
- SQL
- Streamlit
- Power BI
- Jupyter Notebook
- VS Code

## 4. Datasets

The project uses three datasets:

1. `flipkart_other_products.csv` – Product details, pricing, discounts, ratings and stock information.
2. `flipkart_category_catalog.json` – Category-wise and subcategory-wise product information.
3. `flipkart_seller_performance.json` – Seller-wise product information, ratings, reviews and stock status.

## 5. Project Workflow

1. Imported the datasets using Python.
2. Performed data cleaning and preprocessing.
3. Conducted exploratory data analysis.
4. Converted JSON data into structured Pandas DataFrames.
5. Created PostgreSQL tables.
6. Imported the cleaned datasets into PostgreSQL.
7. Connected PostgreSQL with Python and Streamlit.
8. Developed a dashboard to visualize business information.

## 6. Database Tables

Database name: `flipkart_db`

| Table | Records |
|---|---:|
| flipkart_products | 33,334 |
| category_catalog | 33,333 |
| seller_performance | 33,333 |

## 7. Dashboard Features

- Business Overview
- Total Products
- Average Product Rating
- Average Discount
- Average Retail Price
- Category Analysis
- Subcategory Analysis
- Seller Performance
- Stock Availability
- Product Data Preview

## 8. Dashboard Results

The dashboard displays the following verified product overview metrics:

- Total Products: 33,334
- Average Rating: 3.99
- Average Discount: 49.61%
- Average Retail Price: ₹97,252.79

## 9. How to Run the Project

1. Clone or download the project repository.
2. Open the project folder in VS Code.
3. Install the required Python packages:

   `pip install -r requirements.txt`

4. Ensure PostgreSQL is running and the database `flipkart_db` is available.
5. Start the Streamlit application:

   `streamlit run app/app.py`

6. Enter your PostgreSQL password in the dashboard sidebar.

## 10. Conclusion

This project demonstrates how Python, SQL and business intelligence tools can be used together to analyze product information, understand seller performance, examine category distribution and visualize business metrics.

## 11. Author

Flipkart Product Analytics & Business Intelligence Project