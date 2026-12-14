"""AI Capex Cycle dashboard, public version. This file is the app's entry point.

Run:   streamlit run ai_boom_dashboard.py
Keys:  FRED_API_KEY and BEA_API_KEY (recommended) and FMP_API_KEY (optional), in Streamlit secrets
       or environment variables. Without BEA_API_KEY the quarterly GDP-contribution chart is incomplete
       and says so.
"""
import streamlit as st

st.set_page_config(page_title="AI Capex Cycle", layout="wide",
                   initial_sidebar_state="collapsed")

import ai_dashboard as ai  # noqa: E402
import brand  # noqa: E402

PAGES = [
    st.Page(ai.page(ai.real_economy_page), title="Real economy", url_path="real-economy", default=True),
    st.Page(ai.page(ai.firm_page), title="Firm level", url_path="firms"),
    st.Page(ai.page(ai.markets_page), title="Financial markets", url_path="markets"),
    st.Page(ai.page(ai.leading_page), title="Leading signals", url_path="leading"),
    st.Page(ai.page(ai.labor_page), title="Labor market", url_path="labor"),
    st.Page(ai.page(ai.compute_page), title="Compute prices", url_path="compute"),
]
current = st.navigation(PAGES, position="hidden")
brand.header("AI Capex Cycle", "AI Capex")
brand.page_menu(PAGES, current)
current.run()
