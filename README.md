# AI Capex Cycle

AI Capex dashboard has six pages (Real economy, Firm level,
Financial markets, Leading signals, Labor market, Compute prices). 

## Update the live app

Upload every file in this folder, including the `.streamlit` folder, to the GitHub repository
`annawyw/aidashboard`, replacing the files there. Streamlit redeploys on its own.

## Keys (Streamlit: app Settings → Secrets)

    FRED_API_KEY = "..."   # recommended
    BEA_API_KEY = "..."    # needed for data centers and power in the quarterly GDP-contribution chart
    FMP_API_KEY = "..."    # optional; prices and cash flows fall back to Yahoo Finance

Never upload `.streamlit/secrets.toml`.

## Run locally

    pip install -r requirements.txt
    streamlit run ai_boom_dashboard.py
