import streamlit as st
import mysql.connector
import pandas as pd
import plotly.express as px
import os
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(page_title="Dashboard", layout="wide")
st.markdown("# :blue[Revenue & Business Insights]")

conn = mysql.connector.connect(
    host="mysql-21054b05-hiba34336-fddf.d.aivencloud.com",
    port=18993,
    user="avnadmin",
    password=os.getenv("AIVEN_DB_PASSWORD"),
    database="defaultdb",
    ssl_disabled=False
)

# --- Chart 1: Top revenue categories ---
st.subheader("💰 Top 10 Revenue-Generating Categories")
st.write("This chart ranks the top 10 product categories by total revenue generated across all 112,650 orders in the dataset.")

query1 = """
SELECT
    p.product_category_english,
    SUM(f.price) AS total_revenue
FROM fact_order_items f
JOIN dim_products p ON f.product_id = p.product_id
GROUP BY p.product_category_english
ORDER BY total_revenue DESC
LIMIT 10
"""
df1 = pd.read_sql(query1, conn)
fig1 = px.bar(
    df1, x="product_category_english", y="total_revenue",
    color="total_revenue", color_continuous_scale="Blues",
    labels={"product_category_english": "Category", "total_revenue": "Total Revenue (R$)"}
)
fig1.update_layout(showlegend=False)
st.plotly_chart(fig1, use_container_width=True)
st.caption("Health & beauty and watches/gifts lead revenue, close to each other (~$50K apart), with a clear drop-off after the top 3 categories.")

st.divider()

# --- Chart 2: Freight cost by state ---
st.subheader("🚚 Average Freight Cost by State")
st.write("This chart shows which Brazilian states have the highest average shipping cost per order.")

query2 = """
SELECT
    c.customer_state,
    AVG(f.freight_value) AS avg_freight
FROM fact_order_items f
JOIN dim_customers c ON f.customer_unique_id = c.customer_unique_id
GROUP BY c.customer_state
ORDER BY avg_freight DESC
LIMIT 10
"""
df2 = pd.read_sql(query2, conn)
fig2 = px.bar(
    df2, x="customer_state", y="avg_freight",
    color="avg_freight", color_continuous_scale="Reds",
    labels={"customer_state": "State", "avg_freight": "Avg Freight Cost (R$)"}
)
fig2.update_layout(showlegend=False)
st.plotly_chart(fig2, use_container_width=True)
st.caption("Freight costs are highest in Brazil's remote northern states (RR, PB, RO) — consistent with their distance from major distribution hubs.")

st.divider()

# --- Chart 3: Delivery delay vs review score ---
st.subheader("⭐ Delivery Timing vs. Review Score")
st.write("This chart compares how early or late deliveries arrived, on average, for each review score.")

query3 = """
SELECT
    r.review_score,
    AVG(DATEDIFF(o.order_delivered_customer_date, o.order_estimated_delivery_date)) AS avg_delay_days
FROM olist_orders_dataset o
JOIN olist_order_reviews_dataset r ON o.order_id = r.order_id
WHERE o.order_delivered_customer_date IS NOT NULL
GROUP BY r.review_score
ORDER BY r.review_score
"""
df3 = pd.read_sql(query3, conn)
fig3 = px.bar(
    df3, x="review_score", y="avg_delay_days",
    color="avg_delay_days", color_continuous_scale="Greens_r",
    labels={"review_score": "Review Score (Stars)", "avg_delay_days": "Avg Days vs. Estimate"}
)
fig3.update_layout(showlegend=False)
st.plotly_chart(fig3, use_container_width=True)
st.caption("Negative values mean early delivery. Even 1-star orders arrived ~4 days early on average, but 5-star orders arrived ~14 days early — timing margin matters more than simply avoiding lateness.")

conn.close()