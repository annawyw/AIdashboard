# AI Capex Dashboard

A Streamlit dashboard on the AI investment cycle, in six pages: Real economy, Firm level, Financial markets,
Leading signals, Labor market and Compute prices.

Files: `ai_boom_dashboard.py` is the entry point, `ai_dashboard.py` holds the pages and data downloads,
`ai_boom_reference.py` holds figures without a free data feed (each with its source), `brand.py` is the
page title and styling, and `store.py` keeps saved copies of the downloads.

## Update the live app

Upload every file in this folder, including the `.streamlit` folder, to the app's GitHub repository,
replacing the files there. Streamlit redeploys on its own.

## Keys (Streamlit: app Settings → Secrets)

    FRED_API_KEY = "..."   # recommended
    BEA_API_KEY = "..."    # needed for data centers and power in the quarterly GDP-contribution chart
    FMP_API_KEY = "..."    # optional; prices and cash flows fall back to Yahoo Finance

Never upload `.streamlit/secrets.toml`.

## Run locally

    pip install -r requirements.txt
    streamlit run ai_boom_dashboard.py
