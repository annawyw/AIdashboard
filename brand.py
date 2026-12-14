"""Header for the AI Capex dashboard: the dashboard's name as a plain black text title, the page styling,
and the page menu as a horizontal row (no sidebar). No banner and no logo.
"""
from __future__ import annotations

import streamlit as st

FONTS = ("https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500"
         "&family=IBM+Plex+Sans+Condensed:wght@500;600;700&family=IBM+Plex+Sans:wght@400;500;600&display=swap")
SITE_COLORS = {"AI Capex": "#6d3fd1"}  # this dashboard's colour in the site's logo bars


NAVY = "#13233f"      # headings, buttons and tiles
LINK_BLUE = "#6fa8ff"
DEEP_BLUE = "#2f6fd6"  # links and buttons on white, as on the landing page
MUTED = "#5a6880"
LINE = "#e1e6ef"  # thin borders


def header(title: str, section: str = "") -> None:
    """Plain black text title in the page's heading font; hides the sidebar. `section` is unused (kept so
    the call is the same as before)."""
    import html as _html
    title_html = _html.escape(title)
    st.html(f"""
<style>
  @import url("{FONTS}");
  /* Same type as the landing page: IBM Plex Sans for text, Plex Sans Condensed for headings. */
  [data-testid="stMain"] h1, [data-testid="stMain"] h2,
  [data-testid="stMain"] h3, [data-testid="stMain"] h4 {{
    font-family:"IBM Plex Sans Condensed","Arial Narrow",system-ui,sans-serif !important;
    letter-spacing:-.01em; line-height:1.15 !important; }}
  [data-testid="stMain"] h1, [data-testid="stMain"] h2 {{
    font-size:30px !important; font-weight:700 !important; padding-top:.2rem; }}
  [data-testid="stMain"] h3 {{ font-size:22px !important; font-weight:600 !important; }}
  [data-testid="stMain"] h4 {{ font-size:18px !important; font-weight:600 !important; }}
  /* Page width: the same as the landing page (its .wrap is 1400px wide with 16px side padding), wide enough for the bar on one row */
  [data-testid="stMainBlockContainer"], [data-testid="stAppViewBlockContainer"], .stMain .block-container {{
    max-width:1400px !important; margin-left:auto !important; margin-right:auto !important;
    padding-left:16px !important; padding-right:16px !important; }}
  /* Landing-page scheme: navy headings, deep-blue links, pill buttons, mono only for small labels */
  [data-testid="stMain"] h1, [data-testid="stMain"] h2, [data-testid="stMain"] h3,
  [data-testid="stMain"] h4, [data-testid="stMain"] h5 {{ color:{NAVY} !important; }}
  [data-testid="stMain"] h1, [data-testid="stMain"] h2 {{ font-weight:600 !important; letter-spacing:-.015em; }}
  [data-testid="stMain"] a {{ color:{DEEP_BLUE}; }}
  [data-testid="stCaptionContainer"], [data-testid="stCaptionContainer"] p {{ color:{MUTED} !important; }}
  /* buttons: solid navy pill (primary), outlined blue pill (secondary) */
  [data-testid="stBaseButton-primary"], [data-testid="stBaseButton-primaryFormSubmit"] {{
    background:{NAVY} !important; border-color:{NAVY} !important; color:#fff !important; border-radius:999px !important; }}
  [data-testid="stBaseButton-primary"]:hover, [data-testid="stBaseButton-primaryFormSubmit"]:hover {{
    background:{DEEP_BLUE} !important; border-color:{DEEP_BLUE} !important; }}
  [data-testid="stBaseButton-secondary"], [data-testid="stBaseButton-secondaryFormSubmit"] {{ border-radius:999px !important;
    background:{NAVY} !important; border:1px solid {NAVY} !important; color:#fff !important; }}
  [data-testid="stBaseButton-secondary"] *, [data-testid="stBaseButton-secondaryFormSubmit"] * {{ color:#fff !important; }}
  [data-testid="stBaseButton-secondary"] p, [data-testid="stBaseButton-secondaryFormSubmit"] p {{
    font-family:"IBM Plex Mono",ui-monospace,monospace !important; }}
  [data-testid="stBaseButton-secondary"]:hover, [data-testid="stBaseButton-secondaryFormSubmit"]:hover {{
    background:{DEEP_BLUE} !important; border-color:{DEEP_BLUE} !important; }}
  [data-testid="stDownloadButton"] button {{ border-radius:999px !important; color:{DEEP_BLUE} !important;
    border:1px solid {DEEP_BLUE} !important; background:#fff !important; }}
  [data-testid="stDownloadButton"] button * {{ color:{DEEP_BLUE} !important; }}
  [data-testid="stDownloadButton"] button p {{ font-family:"IBM Plex Mono",ui-monospace,monospace !important; }}
  [data-testid="stDownloadButton"] button:hover {{ background:rgba(47,111,214,.08) !important; }}
  /* page tabs (pills) and segmented controls: outlined blue pills, active one solid navy */
  [data-testid="stBaseButton-pills"], [data-testid="stBaseButton-segmented_control"] {{ border-radius:999px !important;
    color:{DEEP_BLUE} !important; border:1.5px solid rgba(47,111,214,.40) !important; background:#fff !important; }}
  [data-testid="stBaseButton-pills"]:hover, [data-testid="stBaseButton-segmented_control"]:hover {{
    border-color:{DEEP_BLUE} !important; background:rgba(47,111,214,.08) !important; }}
  [data-testid="stBaseButton-pillsActive"], [data-testid="stBaseButton-segmented_controlActive"] {{ border-radius:999px !important;
    background:{NAVY} !important; border:1.5px solid {NAVY} !important; color:#fff !important; }}
  [data-testid="stBaseButton-pillsActive"] *, [data-testid="stBaseButton-segmented_controlActive"] * {{ color:#fff !important; }}
  /* tabs */
  [data-baseweb="tab"] {{ color:{MUTED}; font-weight:500; }}
  [data-baseweb="tab"][aria-selected="true"] {{ color:{NAVY} !important; }}
  [data-baseweb="tab-highlight"] {{ background-color:{DEEP_BLUE} !important; }}
  /* metric tiles: white card with a navy top rule, small mono label, navy number, pill tag */
  [data-testid="stMetric"] {{ background:#fff; border:1px solid {LINE}; border-top:3px solid {NAVY}; border-radius:10px;
    padding:14px 16px !important; height:100%; }}
  [data-testid="stMetricLabel"], [data-testid="stMetricLabel"] p {{ font-family:"IBM Plex Mono",ui-monospace,monospace !important;
    font-size:11.5px !important; font-weight:500 !important; letter-spacing:.1em; text-transform:uppercase;
    color:{MUTED} !important; }}
  [data-testid="stMetricValue"], [data-testid="stMetricValue"] * {{ font-family:"IBM Plex Sans",system-ui,sans-serif !important;
    font-weight:600 !important; color:{NAVY} !important; font-variant-numeric:tabular-nums; }}
  [data-testid="stMetricDelta"] {{ border-radius:999px !important; font-family:"IBM Plex Mono",ui-monospace,monospace !important;
    font-size:12px !important; }}
  [data-testid="stMetricDelta"] div, [data-testid="stMetricDelta"] p {{ font-family:inherit !important; font-size:inherit !important; }}
  /* page menus: the dashboard bar in reverse. White strip with a light-blue edge (page menus only; filter
     pills elsewhere get the same pills without the strip) */
  :is([class*="st-key-aic_pg_"], [class*="st-key-fc_pg_"], [class*="st-key-fiscal_pg_"]) .stButtonGroup > div {{ background:#fff; border:1px solid rgba(111,168,255,.55);
    border-radius:999px; padding:5px; width:fit-content !important; gap:6px; }}
  /* pills: navy text in light-blue outlines; the chosen one solid navy with white text */
  button[data-variant="pills"] {{ background:#fff !important; color:{NAVY} !important;
    border:1px solid rgba(111,168,255,.6) !important; border-radius:999px !important; }}
  button[data-variant="pills"] * {{ color:{NAVY} !important; }}
  button[data-variant="pills"]:hover {{ border-color:{LINK_BLUE} !important; background:rgba(111,168,255,.14) !important; }}
  button[data-variant="pills"][aria-checked="true"] {{ background:{NAVY} !important; border-color:{NAVY} !important; }}
  button[data-variant="pills"][aria-checked="true"] * {{ color:#fff !important; }}
  button[data-variant="pills"], [data-testid^="stBaseButton-pills"] {{ font-family:"IBM Plex Mono",ui-monospace,monospace !important; }}
  button[data-variant="pills"] p, [data-testid^="stBaseButton-pills"] p {{ font-family:inherit !important; font-size:13px !important; }}
  /* custom KPI cards on the Fiscal pages: same tile as st.metric */
  [data-testid="stMain"] .ds-kpi {{ background:#fff !important; border:1px solid {LINE} !important;
    border-top:3px solid {NAVY} !important; border-radius:10px !important; }}
  [data-testid="stMain"] .ds-kpi .k {{ color:{MUTED} !important; letter-spacing:.1em !important; }}
  [data-testid="stMain"] .ds-kpi .v {{ font-family:"IBM Plex Sans",system-ui,sans-serif !important; color:{NAVY} !important; }}
  /* tabs: mono labels, navy underline */
  [data-baseweb="tab"], [data-baseweb="tab"] p {{ font-family:"IBM Plex Mono",ui-monospace,monospace !important; font-size:13px !important; }}
  [data-baseweb="tab-highlight"] {{ background-color:{NAVY} !important; }}
  /* inputs: thin outlined pills */
  [data-testid="stNumberInputContainer"], [data-baseweb="select"] > div {{ border:1px solid {LINE} !important;
    border-radius:999px !important; background:#fff !important; overflow:hidden; }}
  [data-testid="stNumberInputContainer"] input, [data-testid="stNumberInputContainer"] button {{ background:#fff !important; }}
  [data-testid="stWidgetLabel"] p {{ color:{MUTED} !important; }}
  /* bordered containers and expanders: same thin border and soft shadow as the landing cards */
  [data-testid="stVerticalBlockBorderWrapper"]:has(> div > [data-testid="stVerticalBlock"]) {{ border-color:{LINE} !important; border-radius:12px !important; }}
  [data-testid="stExpander"] details {{ border-color:{LINE} !important; border-radius:12px !important; }}
  [data-testid="stSidebar"], [data-testid="stSidebarCollapsedControl"],
  [data-testid="stSidebarNav"], [data-testid="collapsedControl"] {{ display: none !important; }}
  .aic-title {{ color:#000; font:700 44px/1.1 "IBM Plex Sans Condensed","Arial Narrow",system-ui,sans-serif;
    letter-spacing:-.01em; margin:-8px 0 14px; }}
  @media (max-width:860px) {{ .aic-title {{ font-size:32px; }} }}
  @media (max-width:560px) {{ .aic-title {{ font-size:26px; }} }}
</style>
<div class="aic-title">{title_html}</div>""")


def page_menu(pages: list, current) -> None:
    """Horizontal page menu (only when the dashboard has more than one page)."""
    if len(pages) < 2:
        return
    titles = [p.title for p in pages]
    choice = st.pills("Page", titles, default=current.title, label_visibility="collapsed",
                      key=f"aic_pg_{current.url_path}")
    if choice and choice != current.title:
        st.switch_page(pages[titles.index(choice)])
