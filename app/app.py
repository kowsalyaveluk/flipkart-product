
import streamlit as st
import pandas as pd
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

st.set_page_config(
    page_title="Flipkart Analytics Dashboard",
    page_icon="🛒",
    layout="wide"
)

st.title("🛒 Flipkart Product Analytics Dashboard")
st.caption("Product and Business Intelligence Dashboard")

st.sidebar.header("Database Connection")

db_password = st.sidebar.text_input(
    "PostgreSQL Password",
    type="password"
)

if db_password:
    try:
        url = URL.create(
            "postgresql+psycopg2",
            username="postgres",
            password=db_password,
            host="127.0.0.1",
            port=5432,
            database="flipkart_db"
        )

        engine = create_engine(url)

        with engine.connect() as conn:
            st.sidebar.success("Database connected!")

            # 1. Product overview
            summary = pd.read_sql(text("""
                SELECT
                    COUNT(*) AS total_products,
                    ROUND(AVG(rating)::numeric, 2) AS average_rating,
                    ROUND(AVG(discount_percentage)::numeric, 2)
                        AS average_discount,
                    ROUND(AVG(retail_price)::numeric, 2)
                        AS average_retail_price
                FROM public.flipkart_products
            """), conn)

            # 2. Category analysis
            category_data = pd.read_sql(text("""
                SELECT
                    category,
                    COUNT(*) AS total_products,
                    ROUND(AVG(rating)::numeric, 2) AS average_rating,
                    ROUND(AVG(discount_percentage)::numeric, 2)
                        AS average_discount
                FROM public.category_catalog
                GROUP BY category
                ORDER BY total_products DESC
            """), conn)

            # 3. Subcategory analysis
            subcategory_data = pd.read_sql(text("""
                SELECT
                    sub_category,
                    COUNT(*) AS total_products
                FROM public.category_catalog
                GROUP BY sub_category
                ORDER BY total_products DESC
            """), conn)

            # 4. Seller analysis
            seller_data = pd.read_sql(text("""
                SELECT
                    seller_name,
                    COUNT(*) AS total_products,
                    ROUND(AVG(rating)::numeric, 2) AS average_rating,
                    SUM(review_count) AS total_reviews
                FROM public.seller_performance
                GROUP BY seller_name
                ORDER BY total_products DESC
            """), conn)

            # 5. Stock analysis
            stock_data = pd.read_sql(text("""
                SELECT
                    stock_status,
                    COUNT(*) AS total_products
                FROM public.seller_performance
                GROUP BY stock_status
                ORDER BY total_products DESC
            """), conn)

            # 6. Product preview
            product_data = pd.read_sql(text("""
                SELECT *
                FROM public.flipkart_products
                ORDER BY product_id
                LIMIT 1000
            """), conn)

        # BUSINESS OVERVIEW
        st.header("📊 Business Overview")

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "Total Products",
            f"{summary['total_products'].iloc[0]:,}"
        )

        col2.metric(
            "Average Rating",
            f"{summary['average_rating'].iloc[0]:.2f} ⭐"
        )

        col3.metric(
            "Average Discount",
            f"{summary['average_discount'].iloc[0]:.2f}%"
        )

        col4.metric(
            "Average Retail Price",
            f"₹{summary['average_retail_price'].iloc[0]:,.2f}"
        )

        st.divider()

        # CATEGORY ANALYSIS
        st.header("📦 Category Analysis")

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("Products by Category")
            st.bar_chart(
                category_data.set_index("category")["total_products"]
            )

        with col2:
            st.subheader("Products by Subcategory")
            st.bar_chart(
                subcategory_data.set_index("sub_category")["total_products"]
            )

        st.subheader("Category Performance")
        st.dataframe(category_data, use_container_width=True)

        st.divider()

        # SELLER ANALYSIS
        st.header("🏪 Seller Performance")

        st.subheader("Products by Seller")
        st.bar_chart(
            seller_data.set_index("seller_name")["total_products"]
        )

        st.subheader("Seller Details")
        st.dataframe(seller_data, use_container_width=True)

        st.divider()

        # STOCK ANALYSIS
        st.header("📋 Stock Availability")

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("Stock Status Distribution")
            st.bar_chart(
                stock_data.set_index("stock_status")["total_products"]
            )

        with col2:
            st.subheader("Stock Details")
            st.dataframe(stock_data, use_container_width=True)

        st.divider()

        # PRODUCT PREVIEW
        st.header("🔍 Product Data Preview")

        st.dataframe(
            product_data,
            use_container_width=True
        )

        st.caption("Showing the first 1,000 product records.")

    except Exception as e:
        st.error(f"Dashboard error: {e}")

else:
    st.info("Enter your PostgreSQL password in the left sidebar.")
