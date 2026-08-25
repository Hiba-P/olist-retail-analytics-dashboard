import streamlit as st

st.set_page_config(page_title="Olist Retail Analytics", layout="wide")

st.markdown("# :blue[Understanding Olist's Marketplace Business]")

with st.container(border=True):
    st.write(
        "This project analyzes real e-commerce transaction data from Olist, "
        "a Brazilian marketplace connecting small sellers to major retail platforms. "
        "Olist doesn't sell products itself — it lets small and medium-sized businesses "
        "list their products across Brazil's major online marketplaces through one unified system. "
        "The dataset spans September 2016 to September 2018, covering 99,441 orders "
        "across 3,095 sellers and 71 product categories."
    )

st.divider()

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Orders Analyzed", "112,650")

with col2:
    st.metric("Distinct Customers", "96,096")

with col3:
    st.metric("Date Range", "634 days")

st.divider()

st.subheader("What This Analysis Covers")

with st.expander("📦 Product & Revenue Trends"):
    st.info(
        "Across 71 product categories and 3,095 sellers, which ones drive the most revenue, "
        "and which show little to no real demand — including catching categories with "
        "misleadingly low totals due to very few actual sales."
    )

with st.expander("🚚 Delivery & Logistics"):
    st.warning(
        "Shipping costs vary meaningfully by region across Brazil, with freight "
        "consistently higher for remote northern and northeastern states — "
        "a real logistics pattern tied to distance from major distribution hubs."
    )

with st.expander("⭐ Customer Satisfaction"):
    st.success(
        "Every review tier, even 1-star, saw orders delivered earlier than estimated on average — "
        "but 5-star orders arrived dramatically earlier, suggesting how far ahead "
        "of schedule a delivery lands may matter more than simply avoiding lateness."
    )

with st.expander("🗂️ Data Structure"):
    st.write(
        "Built on a proper star schema — one fact table (order line items) "
        "linked to four dimension tables (customers, products, sellers, dates) — "
        "rather than one flat spreadsheet, avoiding repeated data and matching "
        "how real BI systems are structured."
    )

with st.expander("🤖 AI-Powered Q&A"):
    st.write(
        "A natural-language chatbot lets anyone ask questions about this data directly, "
        "without writing SQL. The AI translates plain English into a query, runs it safely "
        "(SELECT-only, with unsafe queries blocked), and returns real answers grounded in "
        "the actual dataset — verified against manually-derived findings for accuracy."
    )