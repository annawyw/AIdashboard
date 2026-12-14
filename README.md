# AI Capex Cycle (public version)

The public copy of the Eight Thirty Macro AI Capex dashboard: six pages (Real economy, Firm level,
Financial markets, Leading signals, Labor market, Compute prices). It is the same code as the `ai-capex`
app on the Eight Thirty Macro site, with three differences:

- `ai_boom_dashboard.py` is the entry point (the name the Streamlit deployment already uses). It does
  what `app.py` does in `ai-capex`.
- `brand.py` shows a navy banner with the title in text and the site's styling. It has no 8:30 logo and
  no bar of links to the other dashboards, which are not public.
- Messages about a missing BEA key point to the app's secrets, not to the local key file.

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
