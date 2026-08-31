import streamlit as st
import mysql.connector
import pandas as pd
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

st.set_page_config(page_title="Chatbot", layout="wide")
st.markdown("# :blue[Ask the Data]")
st.write("Ask a question about the Olist dataset in plain English. The AI will write and run a SQL query to answer it.")

st.caption("Try asking things like:")
col1, col2, col3 = st.columns(3)
with col1:
    st.code("Which category has the highest revenue?", language=None)
with col2:
    st.code("What state has the highest average freight cost?", language=None)
with col3:
    st.code("How many distinct sellers are there?", language=None)

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

SCHEMA_DESCRIPTION = """
Tables:
- fact_order_items(order_id, order_item_id, customer_unique_id, product_id, seller_id, order_date, price, freight_value)
- dim_customers(customer_unique_id, customer_city, customer_state, customer_zip_code_prefix)
- dim_products(product_id, product_category_english, product_weight_g, product_length_cm, product_height_cm, product_width_cm)
- dim_sellers(seller_id, seller_city, seller_state, seller_zip_code_prefix)
- dim_date(date_key, year, month, month_name, day, weekday, quarter)

Notes:
- customer_state/customer_city refer to where the BUYER is located.
- seller_state/seller_city refer to where the SELLER ships FROM.
- If a question about "state" or "location" is ambiguous, default to customer_state unless the seller is explicitly mentioned.
"""

question = st.text_input("Your question:")

if st.button("Ask") and question:
    prompt = f"""
You are a MySQL expert. Given this schema:
{SCHEMA_DESCRIPTION}

Write ONE MySQL SELECT query to answer this question: "{question}"

Rules:
- Return ONLY the SQL query, no explanation, no markdown formatting, no backticks.
- Only use SELECT statements. Never use INSERT, UPDATE, DELETE, DROP, or ALTER.
"""

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[{"role": "user", "content": prompt}]
    )

    sql_query = response.choices[0].message.content.strip()

    st.subheader("Generated SQL")
    st.code(sql_query, language="sql")

    if not sql_query.lower().startswith("select"):
        st.error("The generated query wasn't a SELECT statement, so it was blocked for safety.")
    else:
        try:
            conn = mysql.connector.connect(
                host="mysql-21054b05-hiba34336-fddf.d.aivencloud.com",
                port=18993,
                user="avnadmin",
                password=os.getenv("AIVEN_DB_PASSWORD"),
                database="defaultdb",
                ssl_disabled=False
            )
            df = pd.read_sql(sql_query, conn)
            conn.close()

            st.subheader("Result")
            st.dataframe(df, use_container_width=True)
        except Exception as e:
            st.error(f"Something went wrong running that query: {e}")