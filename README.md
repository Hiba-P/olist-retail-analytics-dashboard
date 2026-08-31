# Olist Retail Analytics Dashboard

An end-to-end business analytics project built on real Brazilian e-commerce data from Olist, featuring a KPI dashboard and an AI-powered natural-language query assistant.

## Live Demo
[Try it here](https://olist-retail-analytics-dashboard-jhuebpqr7mbymlqlzgsnvb.streamlit.app/)

## Key Findings

- **Top revenue category:** Health & beauty leads with R$1.26M, closely followed by watches/gifts (~R$1.2M), with a clear drop-off after the top 3 categories.
- **Data quality catch:** The lowest-revenue category (security_and_services, R$283) is a data-sparsity artifact — only 2 total sales — not genuine underperformance.
- **Logistics insight:** Freight costs are highest in Brazil's remote northern/northeastern states (RR, PB, RO), consistent with distance from major distribution hubs.
- **Delivery & satisfaction:** All review tiers saw orders arrive earlier than estimated on average, but 5-star orders arrived ~14 days early vs. ~4 days for 1-star — suggesting margin-ahead-of-schedule matters more than simply avoiding lateness.

## Tech Stack

- **Database:** MySQL — custom star schema (1 fact table, 4 dimension tables), hosted on Aiven for production
- **Frontend:** Streamlit (multi-page app)
- **Visualization:** Plotly
- **AI:** Groq API (openai/gpt-oss-20b) for natural-language-to-SQL translation
- **Data:** [Olist Brazilian E-Commerce Public Dataset](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)

## Schema Design

Built as a star schema rather than a flat table, to avoid repeating customer/product/seller details across 112,650+ transaction rows:

- `fact_order_items` — one row per item sold (price, freight, foreign keys to all dimensions)
- `dim_customers` — deduplicated on unique customer, keyed by most recent order location
- `dim_products` — product categories translated to English
- `dim_sellers`
- `dim_date` — precomputed calendar breakdown for time-based analysis

## Features

1. **Business Overview** — narrative primer with key stats and dataset context
2. **Dashboard** — interactive charts covering revenue, logistics, and customer satisfaction
3. **AI Chatbot** — ask questions in plain English; the assistant generates and safely executes SQL (SELECT-only) against the live database

## Running Locally

```bash
git clone <your-repo-url>
cd gcc-retail-dashboard
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run app.py
```

You'll need a cloud or local MySQL instance with the schema loaded, and a `.env` file with `GROQ_API_KEY=your_key_here` and `AIVEN_DB_PASSWORD=your_db_password_here`.