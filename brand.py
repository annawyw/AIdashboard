"""Header for the public AI Capex dashboard: a navy banner with the dashboard's title in text and a chart of two
centuries of US inflation, the site's styling, and the page menu as a horizontal row (no sidebar).

No logo: the 8:30 logo is not used anywhere in the public version. The bar of links to the other dashboards
is left out too, because those dashboards are not public. The banner is a link only if HUB_URL is set.
"""
from __future__ import annotations

import os

import streamlit as st

BRAND = "Eight Thirty Macro"
FONTS = ("https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500"
         "&family=IBM+Plex+Sans+Condensed:wght@500;600;700&family=IBM+Plex+Sans:wght@400;500;600&display=swap")
SITE_COLORS = {"AI Capex": "#6d3fd1"}  # this dashboard's colour in the site's logo bars


def _hub_url() -> str:
    url = os.environ.get("HUB_URL", "")
    if not url:
        try:
            url = st.secrets.get("HUB_URL", "")
        except Exception:  # noqa: BLE001  (no secrets file)
            url = ""
    return str(url).strip()


# Banner chart as an SVG image (st.html strips inline <svg>, so it goes in as a data: URL)
CHART_SRC = "data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCA2NDAgNjQiIHByZXNlcnZlQXNwZWN0UmF0aW89Im5vbmUiPjxsaW5lIHgxPSIwIiB5MT0iNDMuMiIgeDI9IjY0MCIgeTI9IjQzLjIiIHN0cm9rZT0iI2ZmZmZmZiIgc3Ryb2tlLW9wYWNpdHk9Ii4zNSIgc3Ryb2tlLXdpZHRoPSIxIiB2ZWN0b3ItZWZmZWN0PSJub24tc2NhbGluZy1zdHJva2UiLz48cG9seWdvbiBwb2ludHM9IjIuNywzNy44IDQuMiwzNy44IDUuNywzOC44IDcuMiw0MS4wIDguNyw0MS42IDEwLjIsNDEuNiAxMS43LDQyLjYgMTMuMiw0NC41IDE0LjcsNDQuNSAxNi4xLDQyLjYgMTcuNiw0MS42IDE5LjEsNDEuNiAyMC42LDQxLjYgMjIuMSw0MS42IDIzLjYsNDEuOCAyNS4xLDQ1LjMgMjYuNiw0NS41IDI4LjEsNDAuOCAyOS42LDM3LjEgMzEuMCwzNi45IDMyLjUsMzYuOCAzNC4wLDM0LjkgMzUuNSwzMi45IDM3LjAsMzIuOCAzOC41LDMyLjggNDAuMCwzMy4yIDQxLjUsMzUuNSA0My4wLDM4LjEgNDQuNCw0My4zIDQ1LjksNDEuOSA0Ny40LDQxLjkgNDguOSw0MS45IDUwLjQsNDEuNSA1MS45LDM3LjQgNTMuNCwzNy40IDU0LjksMzcuNCA1Ni40LDQxLjAgNTcuOSw0Ni40IDU5LjMsNDQuMyA2MC44LDQyLjAgNjIuMyw0MS42IDYzLjgsNDEuNiA2NS4zLDQxLjYgNjYuOCw0MS42IDY4LjMsNDIuMCA2OS44LDM5LjIgNzEuMywzNi44IDcyLjcsMzYuOCA3NC4yLDM2LjggNzUuNyw0Mi41IDc3LjIsNDYuNiA3OC43LDQ0LjIgODAuMiw0MS44IDgxLjcsNDEuNiA4My4yLDQxLjYgODQuNyw0MS42IDg2LjIsNDEuNiA4Ny42LDQxLjYgODkuMSw0MS42IDkwLjYsMzcuOCA5Mi4xLDMyLjggOTMuNiwzMC43IDk1LjEsMzAuNyA5Ni42LDMwLjggOTguMSwzMy4xIDk5LjYsMzYuNCAxMDEuMCwzOS44IDEwMi41LDM2LjggMTA0LjAsMzYuOCAxMDUuNSwzNi44IDEwNy4wLDQwLjEgMTA4LjUsMzYuOCAxMTAuMCwzNi42IDExMS41LDM2LjYgMTEzLjAsMzYuOSAxMTQuNSwzOS42IDExNS45LDM2LjQgMTE3LjQsMjkuNCAxMTguOSwyMS45IDEyMC40LDEzLjUgMTIxLjksOC4xIDEyMy40LDUuNyAxMjQuOSw0LjEgMTI2LjQsNC4xIDEyNy45LDQuMSAxMjkuMywxNC45IDEzMC44LDMzLjkgMTMyLjMsNDUuNSAxMzMuOCw0Ni45IDEzNS4zLDQ3LjkgMTM2LjgsNDguMCAxMzguMyw0Ni4yIDEzOS44LDQzLjAgMTQxLjMsNDEuOSAxNDIuOCw0MS45IDE0NC4yLDQyLjAgMTQ1LjcsNDQuOSAxNDcuMiw0Ny43IDE0OC43LDQ0LjYgMTUwLjIsNDEuOCAxNTEuNyw0MS42IDE1My4yLDQxLjYgMTU0LjcsNDEuNiAxNTYuMiw0MS42IDE1Ny42LDQzLjIgMTU5LjEsNDYuMCAxNjAuNiw0NS43IDE2Mi4xLDQ1LjcgMTYzLjYsNDQuNyAxNjUuMSw0Mi45IDE2Ni42LDQxLjkgMTY4LjEsNDEuOSAxNjkuNiw0Mi4wIDE3MS4xLDQ3LjMgMTcyLjUsNDUuMiAxNzQuMCw0MC41IDE3NS41LDM2LjkgMTc3LjAsMzYuOSAxNzguNSwzNi45IDE4MC4wLDM3LjkgMTgxLjUsNDAuMyAxODMuMCw0MS42IDE4NC41LDQxLjYgMTg1LjksNDIuMyAxODcuNCw0NC42IDE4OC45LDQ1LjUgMTkwLjQsNDMuMiAxOTEuOSw0MS42IDE5My40LDQxLjYgMTk0LjksNDEuNiAxOTYuNCw0MS42IDE5Ny45LDQxLjYgMTk5LjQsNDEuNiAyMDAuOCw0MS42IDIwMi4zLDQxLjYgMjAzLjgsNDEuNiAyMDUuMyw0MS42IDIwNi44LDQxLjYgMjA4LjMsNDEuNiAyMDkuOCw0MS42IDIxMS4zLDQxLjYgMjEyLjgsNDEuNiAyMTQuMiw0MS42IDIxNS43LDQxLjYgMjE3LjIsNDEuNiAyMTguNyw0MS42IDIyMC4yLDQxLjggMjIxLjcsNDMuOSAyMjMuMiw0Ni4yIDIyNC43LDQ0LjAgMjI2LjIsNDEuOSAyMjcuNyw0MS42IDIyOS4xLDQxLjYgMjMwLjYsNDIuMiAyMzIuMSw0Mi4yIDIzMy42LDQyLjIgMjM1LjEsNDIuMiAyMzYuNiw0Mi4yIDIzOC4xLDQyLjIgMjM5LjYsNDIuMiAyNDEuMSw0Mi4yIDI0Mi41LDQwLjggMjQ0LjAsMzcuOSAyNDUuNSwzNi4xIDI0Ny4wLDM2LjEgMjQ4LjUsMzYuMSAyNTAuMCwzNi4yIDI1MS41LDM2LjQgMjUzLjAsMzcuOCAyNTQuNSw0MC4zIDI1Ni4wLDQxLjYgMjU3LjQsNDEuNiAyNTguOSwzOS45IDI2MC40LDM3LjIgMjYxLjksMzYuOCAyNjMuNCwzNi44IDI2NC45LDM2LjkgMjY2LjQsNDEuMiAyNjcuOSw0MC45IDI2OS40LDM4LjIgMjcwLjgsMzYuOCAyNzIuMywzNi44IDI3My44LDM2LjggMjc1LjMsMzguMSAyNzYuOCwzNy4xIDI3OC4zLDM2LjkgMjc5LjgsMzYuOCAyODEuMywzNy4xIDI4Mi44LDM3LjkgMjg0LjMsMzguNiAyODUuNywzOS4zIDI4Ny4yLDM3LjUgMjg4LjcsMzMuMSAyOTAuMiwyNy41IDI5MS43LDIwLjkgMjkzLjIsMTYuMyAyOTQuNywxNi41IDI5Ni4yLDE2LjcgMjk3LjcsMTcuMiAyOTkuMSwxNy41IDMwMC42LDE4LjMgMzAyLjEsMTkuNyAzMDMuNiwxOS43IDMwNS4xLDE5LjQgMzA2LjYsMjQuOCAzMDguMSw0MS44IDMwOS42LDQ2LjcgMzExLjEsNDEuMyAzMTIuNiwzOS41IDMxNC4wLDM5LjMgMzE1LjUsMzkuNSAzMTcuMCwzOS4zIDMxOC41LDM4LjUgMzIwLjAsMzguNSAzMjEuNSwzOC41IDMyMy4wLDM5LjIgMzI0LjUsNDAuMiAzMjYuMCw0MS44IDMyNy40LDQzLjMgMzI4LjksNDIuOSAzMzAuNCw0Mi4wIDMzMS45LDQxLjkgMzMzLjQsNDEuOSAzMzQuOSw0Mi4wIDMzNi40LDQzLjkgMzM3LjksNDUuOSAzMzkuNCw0OS45IDM0MC45LDUzLjYgMzQyLjMsNTEuMyAzNDMuOCw0Ny4yIDM0NS4zLDQxLjMgMzQ2LjgsMzcuMSAzNDguMywzNy4xIDM0OS44LDM2LjkgMzUxLjMsMzcuMiAzNTIuOCwzNy45IDM1NC4zLDM4LjUgMzU1LjcsMzcuMSAzNTcuMiwzNi44IDM1OC43LDM2LjggMzYwLjIsMzYuOSAzNjEuNyw0MC44IDM2My4yLDQzLjAgMzY0LjcsNDEuOCAzNjYuMiwzOS42IDM2Ny43LDM2LjkgMzY5LjIsMzMuNSAzNzAuNiwyOS44IDM3Mi4xLDI2LjcgMzczLjYsMjYuNyAzNzUuMSwyNi43IDM3Ni42LDI4LjEgMzc4LjEsMzEuMiAzNzkuNiwzNC41IDM4MS4xLDM3LjIgMzgyLjYsMzUuNCAzODQuMCwzMS4yIDM4NS41LDI3LjQgMzg3LjAsMjMuNiAzODguNSwyMS43IDM5MC4wLDIxLjcgMzkxLjUsMjEuNyAzOTMuMCwyNS4wIDM5NC41LDI5LjQgMzk2LjAsMzQuOSAzOTcuNSwzOS41IDM5OC45LDM1LjIgNDAwLjQsMzEuMCA0MDEuOSwzMC44IDQwMy40LDMwLjggNDA0LjksMzEuNyA0MDYuNCwzNS40IDQwNy45LDM4LjggNDA5LjQsMzkuOCA0MTAuOSw0MC44IDQxMi4zLDQxLjAgNDEzLjgsNDEuMyA0MTUuMyw0MC44IDQxNi44LDM5LjUgNDE4LjMsMzguMiA0MTkuOCwzNy4xIDQyMS4zLDM2LjggNDIyLjgsMzcuMSA0MjQuMywzNy40IDQyNS44LDM3LjggNDI3LjIsMzguNSA0MjguNywzOS42IDQzMC4yLDM5LjUgNDMxLjcsMzkuNSA0MzMuMiwzOS44IDQzNC43LDQwLjYgNDM2LjIsNDAuNiA0MzcuNyw0MC41IDQzOS4yLDQwLjUgNDQwLjYsNDAuNSA0NDIuMSw0MC41IDQ0My42LDQwLjMgNDQ1LjEsMzkuMyA0NDYuNiwzOC41IDQ0OC4xLDM3LjYgNDQ5LjYsMzcuNCA0NTEuMSwzNy41IDQ1Mi42LDM3LjEgNDU0LjEsMzYuMSA0NTUuNSwzNS4yIDQ1Ny4wLDM0LjUgNDU4LjUsMzMuOSA0NjAuMCwzMy44IDQ2MS41LDMzLjUgNDYzLjAsMzMuNSA0NjQuNSwzMy43IDQ2Ni4wLDM0LjUgNDY3LjUsMzUuNSA0NjguOSwzNC45IDQ3MC40LDMyLjcgNDcxLjksMjkuNyA0NzMuNCwyNi41IDQ3NC45LDI2LjQgNDc2LjQsMjYuMyA0NzcuOSwyNi41IDQ3OS40LDI4LjAgNDgwLjksMjkuNSA0ODIuNCwzMS44IDQ4My44LDMyLjIgNDg1LjMsMzEuNyA0ODYuOCwzMC4xIDQ4OC4zLDI3LjUgNDg5LjgsMjUuNiA0OTEuMywyNC4wIDQ5Mi44LDIzLjAgNDk0LjMsMjMuMCA0OTUuOCwyMy4wIDQ5Ny4yLDI0LjAgNDk4LjcsMjYuMyA1MDAuMiwyOC41IDUwMS43LDMxLjQgNTAzLjIsMzMuOSA1MDQuNywzNS42IDUwNi4yLDM1LjQgNTA3LjcsMzUuNSA1MDkuMiwzNS44IDUxMC43LDM2LjQgNTEyLjEsMzYuOSA1MTMuNiwzNy41IDUxNS4xLDM2LjYgNTE2LjYsMzYuMiA1MTguMSwzNS45IDUxOS42LDM1LjUgNTIxLjEsMzUuMSA1MjIuNiwzNC44IDUyNC4xLDM0LjQgNTI1LjUsMzMuOSA1MjcuMCwzMy45IDUyOC41LDM0LjUgNTMwLjAsMzUuMiA1MzEuNSwzNi4xIDUzMy4wLDM2LjggNTM0LjUsMzcuNCA1MzYuMCwzNy41IDUzNy41LDM3LjYgNTM5LjAsMzcuOCA1NDAuNCwzNy44IDU0MS45LDM3LjYgNTQzLjQsMzcuNiA1NDQuOSwzNy42IDU0Ni40LDM3LjYgNTQ3LjksMzcuOSA1NDkuNCwzOC4zIDU1MC45LDM4LjggNTUyLjQsMzguOSA1NTMuOCwzOC4yIDU1NS4zLDM3LjUgNTU2LjgsMzYuOCA1NTguMywzNi42IDU1OS44LDM3LjEgNTYxLjMsMzcuNCA1NjIuOCwzNy45IDU2NC4zLDM4LjUgNTY1LjgsMzguNSA1NjcuMywzOC4yIDU2OC43LDM3LjkgNTcwLjIsMzcuNSA1NzEuNywzNy4xIDU3My4yLDM2LjggNTc0LjcsMzcuNiA1NzYuMiwzNy42IDU3Ny43LDM3LjkgNTc5LjIsMzguMSA1ODAuNywzNi44IDU4Mi4xLDM2LjIgNTgzLjYsMzUuOCA1ODUuMSwzNi4yIDU4Ni42LDM5LjEgNTg4LjEsMzkuMyA1ODkuNiwzOC4yIDU5MS4xLDM3LjIgNTkyLjYsMzYuOCA1OTQuMSwzNi45IDU5NS42LDM3LjggNTk3LjAsMzguNSA1OTguNSwzOS4xIDYwMC4wLDQwLjEgNjAxLjUsMzkuMyA2MDMuMCwzOS4zIDYwNC41LDM5LjggNjA2LjAsNDAuMyA2MDcuNSwzOS45IDYwOS4wLDM5LjIgNjEwLjQsMzguOCA2MTEuOSwzOC41IDYxMy40LDM4LjMgNjE0LjksMzguMiA2MTYuNCwzOC4zIDYxNy45LDM4LjggNjE5LjQsMzkuMSA2MjAuOSwzOC4xIDYyMi40LDM1LjQgNjIzLjksMzMuMiA2MjUuMywzMS4wIDYyNi44LDMwLjcgNjI4LjMsMzAuNyA2MjkuOCwzMS4wIDYzMS4zLDMzLjQgNjMyLjgsMzYuMSA2MzQuMywzNi44IDYzNS44LDM3LjYgNjM3LjMsMzcuOSA2MzcuMyw0MC41IDYzNS44LDQwLjIgNjM0LjMsNDAuOCA2MzIuOCw0MC41IDYzMS4zLDQwLjEgNjI5LjgsMzkuMiA2MjguMywzNy44IDYyNi44LDM3LjUgNjI1LjMsNDAuMCA2MjMuOSw0Mi4xIDYyMi40LDQzLjQgNjIwLjksNDMuMiA2MTkuNCw0Mi45IDYxNy45LDQyLjUgNjE2LjQsNDIuMSA2MTQuOSw0MS43IDYxMy40LDQxLjggNjExLjksNDIuMiA2MTAuNCw0Mi44IDYwOS4wLDQzLjYgNjA3LjUsNDQuNSA2MDYuMCw0NS4xIDYwNC41LDQ0LjkgNjAzLjAsNDQuMSA2MDEuNSw0My4xIDYwMC4wLDQyLjcgNTk4LjUsNDIuNyA1OTcuMCw0Mi40IDU5NS42LDQyLjEgNTk0LjEsNDEuNSA1OTIuNiw0MS43IDU5MS4xLDQyLjggNTg5LjYsNDMuOSA1ODguMSw0NC45IDU4Ni42LDQ1LjEgNTg1LjEsNDUuMSA1ODMuNiw0My42IDU4Mi4xLDQwLjggNTgwLjcsNDAuOCA1NzkuMiw0MC43IDU3Ny43LDQwLjUgNTc2LjIsNDAuMiA1NzQuNyw0MC4yIDU3My4yLDQwLjcgNTcxLjcsNDAuOSA1NzAuMiw0MS4yIDU2OC43LDQxLjUgNTY3LjMsNDEuOSA1NjUuOCw0Mi41IDU2NC4zLDQyLjggNTYyLjgsNDIuNSA1NjEuMyw0MS44IDU1OS44LDQwLjkgNTU4LjMsNDAuNyA1NTYuOCw0MS40IDU1NS4zLDQxLjggNTUzLjgsNDIuMiA1NTIuNCw0Mi43IDU1MC45LDQyLjcgNTQ5LjQsNDIuMiA1NDcuOSw0MS44IDU0Ni40LDQxLjQgNTQ0LjksNDAuMiA1NDMuNCw0MC4yIDU0MS45LDQwLjIgNTQwLjQsNDAuNCA1MzkuMCw0MC40IDUzNy41LDQwLjIgNTM2LjAsNDAuMSA1MzQuNSw0MC4wIDUzMy4wLDQwLjUgNTMxLjUsNDAuNSA1MzAuMCw0MC4xIDUyOC41LDM5LjIgNTI3LjAsMzguNSA1MjUuNSwzNy43IDUyNC4xLDM4LjEgNTIyLjYsMzguNSA1MjEuMSwzOS4wIDUxOS42LDM5LjIgNTE4LjEsMzkuOCA1MTYuNiw0MC45IDUxNS4xLDQxLjggNTEzLjYsNDEuOCA1MTIuMSw0MS44IDUxMC43LDQxLjIgNTA5LjIsNDAuMiA1MDcuNywzOS40IDUwNi4yLDQwLjAgNTA0LjcsNDAuNyA1MDMuMiw0MC45IDUwMS43LDM5LjcgNTAwLjIsMzcuOCA0OTguNywzNS43IDQ5Ny4yLDMzLjEgNDk1LjgsMzAuNCA0OTQuMywyOC4yIDQ5Mi44LDI5LjQgNDkxLjMsMzIuMCA0ODkuOCwzNC4wIDQ4OC4zLDM0LjggNDg2LjgsMzUuNCA0ODUuMywzNi4wIDQ4My44LDM2LjUgNDgyLjQsMzcuMCA0ODAuOSwzNy4zIDQ3OS40LDM2LjAgNDc3LjksMzMuNiA0NzYuNCwzMS43IDQ3NC45LDM0LjQgNDczLjQsMzcuMSA0NzEuOSwzOC44IDQ3MC40LDQwLjUgNDY4LjksNDAuNSA0NjcuNSw0MC4xIDQ2Ni4wLDM5LjQgNDY0LjUsMzguNyA0NjMuMCwzNy44IDQ2MS41LDM3LjAgNDYwLjAsMzcuNyA0NTguNSwzOC41IDQ1Ny4wLDM5LjQgNDU1LjUsNDAuNCA0NTQuMSw0MC45IDQ1Mi42LDQwLjggNDUxLjEsNDAuOSA0NDkuNiw0MS44IDQ0OC4xLDQyLjQgNDQ2LjYsNDIuNyA0NDUuMSw0Mi45IDQ0My42LDQyLjkgNDQyLjEsNDMuMSA0NDAuNiw0My4xIDQzOS4yLDQzLjEgNDM3LjcsNDMuMSA0MzYuMiw0My4yIDQzNC43LDQzLjIgNDMzLjIsNDMuMiA0MzEuNyw0Mi45IDQzMC4yLDQzLjEgNDI4LjcsNDMuNCA0MjcuMiw0My42IDQyNS44LDQzLjEgNDI0LjMsNDEuOSA0MjIuOCw0MC45IDQyMS4zLDQxLjcgNDE5LjgsNDIuOCA0MTguMyw0My45IDQxNi44LDQ1LjEgNDE1LjMsNDUuNSA0MTMuOCw0NS4yIDQxMi4zLDQ0LjggNDEwLjksNDQuNCA0MDkuNCw0NC4xIDQwNy45LDQzLjYgNDA2LjQsNDMuMiA0MDQuOSw0Mi4xIDQwMy40LDQwLjkgNDAxLjksNDAuOSA0MDAuNCw0My44IDM5OC45LDQ1LjEgMzk3LjUsNDUuOSAzOTYuMCw0NS45IDM5NC41LDQ1LjggMzkzLjAsNDEuNyAzOTEuNSwzNi4wIDM5MC4wLDMxLjAgMzg4LjUsMzMuMCAzODcuMCwzNy4xIDM4NS41LDQwLjkgMzg0LjAsNDEuOCAzODIuNiw0Mi4yIDM4MS4xLDQyLjcgMzc5LjYsNDIuOSAzNzguMSw0MS45IDM3Ni42LDM4LjggMzc1LjEsMzYuMyAzNzMuNiwzNS4zIDM3Mi4xLDM4LjcgMzcwLjYsNDEuNyAzNjkuMiw0My45IDM2Ny43LDQ1LjIgMzY2LjIsNDYuMyAzNjQuNyw0Ni45IDM2My4yLDQ3LjMgMzYxLjcsNDcuOCAzNjAuMiw0OC4xIDM1OC43LDQ2LjEgMzU3LjIsNDIuOSAzNTUuNyw0My4xIDM1NC4zLDQzLjEgMzUyLjgsNDIuOSAzNTEuMyw0MS45IDM0OS44LDQyLjcgMzQ4LjMsNDguMyAzNDYuOCw1My4zIDM0NS4zLDU2LjYgMzQzLjgsNTguOSAzNDIuMyw1OS4wIDM0MC45LDU5LjAgMzM5LjQsNTguNiAzMzcuOSw1Ny42IDMzNi40LDU1LjMgMzM0LjksNTEuMiAzMzMuNCw0Ny44IDMzMS45LDQ2LjEgMzMwLjQsNDYuNiAzMjguOSw0Ni45IDMyNy40LDQ3LjUgMzI2LjAsNDcuOCAzMjQuNSw0Ny41IDMyMy4wLDQ1LjUgMzIxLjUsNDMuNiAzMjAuMCw0Mi45IDMxOC41LDQ0LjIgMzE3LjAsNDQuOSAzMTUuNSw0NC41IDMxNC4wLDQ3LjggMzEyLjYsNTMuMiAzMTEuMSw1Ni4wIDMwOS42LDU5LjYgMzA4LjEsNTkuNyAzMDYuNiw1OS43IDMwNS4xLDU5LjYgMzAzLjYsNDAuOCAzMDIuMSwyMy45IDMwMC42LDIzLjUgMjk5LjEsMjMuMyAyOTcuNywyMi4wIDI5Ni4yLDIxLjYgMjk0LjcsMjguNCAyOTMuMiwzNC43IDI5MS43LDM5LjIgMjkwLjIsNDMuNCAyODguNyw0My42IDI4Ny4yLDQzLjUgMjg1LjcsNDMuMiAyODQuMyw0Mi45IDI4Mi44LDQyLjUgMjgxLjMsNDEuOCAyNzkuOCw0MS4yIDI3OC4zLDQzLjQgMjc2LjgsNDQuNSAyNzUuMyw0NC41IDI3My44LDQ0LjIgMjcyLjMsNDIuOSAyNzAuOCw0NS4xIDI2OS40LDQ3LjYgMjY3LjksNDkuMyAyNjYuNCw0OS41IDI2NC45LDQ5LjUgMjYzLjQsNDcuOCAyNjEuOSw0NC40IDI2MC40LDQ0LjggMjU4LjksNDQuOCAyNTcuNCw0NC4yIDI1Ni4wLDQ0LjIgMjU0LjUsNDQuOCAyNTMuMCw0NC44IDI1MS41LDQ0LjUgMjUwLjAsNDIuMSAyNDguNSw0MC4xIDI0Ny4wLDQyLjQgMjQ1LjUsNDQuNiAyNDQuMCw0NC44IDI0Mi41LDQ0LjggMjQxLjEsNDQuOCAyMzkuNiw0NC44IDIzOC4xLDQ0LjggMjM2LjYsNDQuOCAyMzUuMSw0NC44IDIzMy42LDQ0LjggMjMyLjEsNDQuOCAyMzAuNiw0NC44IDIyOS4xLDQ2LjEgMjI3LjcsNDguNSAyMjYuMiw1MC4wIDIyNC43LDUwLjAgMjIzLjIsNTAuMCAyMjEuNyw1MC4wIDIyMC4yLDQ5LjkgMjE4LjcsNDguMyAyMTcuMiw0NS42IDIxNS43LDQ0LjIgMjE0LjIsNDQuMiAyMTIuOCw0NC4yIDIxMS4zLDQ0LjIgMjA5LjgsNDQuMiAyMDguMyw0NC4yIDIwNi44LDQ0LjIgMjA1LjMsNDQuMiAyMDMuOCw0NC4yIDIwMi4zLDQ0LjIgMjAwLjgsNDQuMiAxOTkuNCw0NC4yIDE5Ny45LDQ0LjIgMTk2LjQsNDQuMiAxOTQuOSw0NC4yIDE5My40LDQ3LjIgMTkxLjksNDkuNSAxOTAuNCw0OS45IDE4OC45LDQ5LjggMTg3LjQsNDkuNiAxODUuOSw0OS41IDE4NC41LDQ4LjggMTgzLjAsNDYuNiAxODEuNSw0NC44IDE4MC4wLDQ0LjggMTc4LjUsNDQuNSAxNzcuMCw0Ni41IDE3NS41LDUxLjAgMTc0LjAsNTQuNyAxNzIuNSw1Ny43IDE3MS4xLDU3LjcgMTY5LjYsNTcuNyAxNjguMSw1NC42IDE2Ni42LDQ4LjggMTY1LjEsNDkuMCAxNjMuNiw0OC45IDE2Mi4xLDUwLjAgMTYwLjYsNTEuOSAxNTkuMSw1Mi4zIDE1Ny42LDUyLjMgMTU2LjIsNTIuMiAxNTQuNyw0OC44IDE1My4yLDQ2LjMgMTUxLjcsNDkuOCAxNTAuMiw1Mi4zIDE0OC43LDUyLjIgMTQ3LjIsNTIuMiAxNDUuNyw1MS45IDE0NC4yLDUxLjcgMTQyLjgsNTAuMCAxNDEuMyw1MS4yIDEzOS44LDUxLjYgMTM4LjMsNTEuNSAxMzYuOCw1MC42IDEzNS4zLDUwLjUgMTMzLjgsNTAuOSAxMzIuMyw1MC44IDEzMC44LDUwLjUgMTI5LjMsNDkuMCAxMjcuOSw0Ny44IDEyNi40LDMxLjkgMTI0LjksMTQuOSAxMjMuNCwyMi42IDEyMS45LDMwLjQgMTIwLjQsMzcuNSAxMTguOSw0NC41IDExNy40LDQ0LjggMTE1LjksNDQuOCAxMTQuNSw0NC44IDExMy4wLDQ0LjggMTExLjUsNDUuMSAxMTAuMCw1Mi4zIDEwOC41LDU0LjQgMTA3LjAsNTQuNCAxMDUuNSw1NC4yIDEwNC4wLDQ4LjIgMTAyLjUsNDkuNSAxMDEuMCw0OS41IDk5LjYsNDkuNSA5OC4xLDQ2LjMgOTYuNiw0MS41IDk1LjEsMzkuNSA5My42LDQ0LjUgOTIuMSw0NC44IDkwLjYsNDQuOCA4OS4xLDQ0LjIgODcuNiw0NC4yIDg2LjIsNDQuMiA4NC43LDQ0LjIgODMuMiw0Ni4xIDgxLjcsNDguNiA4MC4yLDUwLjkgNzguNyw1My4yIDc3LjIsNTQuNCA3NS43LDU0LjQgNzQuMiw1NC40IDcyLjcsNTAuMCA3MS4zLDQ5LjMgNjkuOCw0OS41IDY4LjMsNDkuNSA2Ni44LDQ4LjggNjUuMyw0Ni4zIDYzLjgsNDYuMyA2Mi4zLDQ4LjggNjAuOCw1MC45IDU5LjMsNTIuNyA1Ny45LDUzLjYgNTYuNCw1My42IDU0LjksNTMuMyA1My40LDQ5LjUgNTEuOSw1My4yIDUwLjQsNTMuMyA0OC45LDUzLjIgNDcuNCw1MS4wIDQ1LjksNTIuNSA0NC40LDUyLjcgNDMuMCw1Mi43IDQxLjUsNTAuOSA0MC4wLDQ1LjEgMzguNSwzOS43IDM3LjAsMzkuMSAzNS41LDQwLjEgMzQuMCw0MC4xIDMyLjUsNDIuMSAzMS4wLDQ2LjYgMjkuNiw1MC4wIDI4LjEsNTIuMCAyNi42LDUzLjMgMjUuMSw1My4zIDIzLjYsNTMuMyAyMi4xLDUxLjAgMjAuNiw0Ni45IDE5LjEsNDYuNiAxNy42LDQ4LjYgMTYuMSw0OC45IDE0LjcsNDguOSAxMy4yLDQ4LjkgMTEuNyw0OC45IDEwLjIsNDguMyA4LjcsNDYuNiA3LjIsNDQuOSA1LjcsNDQuOCA0LjIsNDQuNiAyLjcsNDMuMSIgZmlsbD0iIzZmYThmZiIgc3Ryb2tlPSIjNmZhOGZmIiBzdHJva2Utd2lkdGg9IjEuMiIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIgdmVjdG9yLWVmZmVjdD0ibm9uLXNjYWxpbmctc3Ryb2tlIi8+PC9zdmc+"
NAVY = "#13233f"      # banner and dashboard bar
LINK_BLUE = "#6fa8ff"
DEEP_BLUE = "#2f6fd6"  # links and buttons on white, as on the landing page
MUTED = "#5a6880"
LINE = "#e1e6ef"  # dashboard links, same blue as the inflation chart


# Banner trivia: each dashboard draws from its own list (picked at random for each visit).
# Every item is (fact, source, link) and was checked against the source page in November 2026.
# Add only facts confirmed on a primary or authoritative page, and give that page.
FACTS_BY = {
    'AI Capex': [
        ("Robert Solow, 1987: 'You can see the computer age everywhere but in the productivity statistics.'",
         'New York Times Book Review, 12 Jul 1987 (citation: Stand-Up Economist)', 'https://standupeconomist.com/solows-computer-age-quote-a-definitive-citation/'),
        ('In 1965 Gordon Moore projected 65,000 components per chip by 1975, a doubling every year.',
         'Computer History Museum', 'https://www.computerhistory.org/semiconductor/timeline/1965-Moore.html'),
        ('In 1975 Moore slowed his forecast to a doubling every two years.',
         'Computer History Museum', 'https://www.computerhistory.org/semiconductor/timeline/1965-Moore.html'),
        ('ENIAC, finished in 1946, weighed 27 tonnes and ran on 17,468 vacuum tubes and 150 kilowatts.',
         'Guinness World Records', 'https://www.guinnessworldrecords.com/world-records/first-general-purpose-electronic-computer'),
        ("Software has counted as investment in U.S. GDP since BEA's 1999 comprehensive revision.",
         'Bureau of Economic Analysis, Oct 1999 release', 'https://www.bea.gov/news/1999/gross-domestic-product-3rd-quarter-1999-advance-revised-estimates-1959-99'),
    ],
}
FACTS = [f for v in FACTS_BY.values() for f in v]  # any dashboard without its own list

def header(title: str, section: str) -> None:
    """Navy banner (title in text + two centuries of US inflation, no logo); hides the sidebar."""
    hub = _hub_url()
    import random as _random
    import html as _html
    pool = FACTS_BY.get(section) or FACTS
    fk = f"_etm_fact_{section}"
    if fk not in st.session_state:
        st.session_state[fk] = _random.randrange(len(pool))
    _ft, _fs, _fu = pool[st.session_state[fk] % len(pool)]
    fact, fsrc, furl = _html.escape(_ft), _html.escape(_fs), _html.escape(_fu)
    import html as _h2
    title_html = _h2.escape(title)
    mast_open = (f'<a class="etm-mast" href="{_h2.escape(hub)}" target="_top">'
                 if hub else '<div class="etm-mast" role="banner">')
    mast_close = "</a>" if hub else "</div>"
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
  [data-testid="stMain"] a:not(.etm-mast):not(.etm-dir a) {{ color:{DEEP_BLUE}; }}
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
  :is([class*="st-key-etm_pg_"], [class*="st-key-fc_pg_"], [class*="st-key-fiscal_pg_"]) .stButtonGroup > div {{ background:#fff; border:1px solid rgba(111,168,255,.55);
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
  .etm-mast {{ display:flex; align-items:center; gap:28px; background:{NAVY}; color:#fff; border-radius:12px;
    padding:30px 40px; margin:-8px 0 10px; text-decoration:none; }}
  .etm-title {{ flex:none; color:#fff; font:700 44px/1 "IBM Plex Sans Condensed","Arial Narrow",system-ui,sans-serif;
    letter-spacing:-.01em; white-space:nowrap; }}
  .etm-chart {{ flex:1 1 auto; min-width:120px; height:68px; width:100%; object-fit:fill; }}
  .etm-fact {{ flex:0 0 250px; display:flex; flex-direction:column; gap:5px; align-self:center;
    border-left:1px solid rgba(111,168,255,.35); padding-left:20px; }}
  .etm-fact .k {{ font:500 11.5px/1 "IBM Plex Mono",ui-monospace,monospace; letter-spacing:.14em;
    text-transform:uppercase; color:{LINK_BLUE}; }}
  .etm-fact .t {{ font:400 13.5px/1.4 "IBM Plex Sans",system-ui,sans-serif; color:rgba(255,255,255,.88); }}
  .etm-fact .s {{ font:400 10.5px/1.3 "IBM Plex Sans",system-ui,sans-serif; color:rgba(255,255,255,.5); }}
  /* one row: the page is 1400px wide so all 14 pills fit; in a narrower window the bar wraps, never cut off (Dec 7, 2026) */
  .etm-dir {{ display:flex; flex-wrap:nowrap; justify-content:space-between; align-items:center; gap:6px; background:{NAVY};
    border-radius:12px; padding:12px 18px; margin:0 0 16px; white-space:nowrap; }}
  @media (max-width:1389px) {{ .etm-dir {{ flex-wrap:wrap; justify-content:center; gap:8px 6px; }} }}
  .etm-dir::-webkit-scrollbar {{ display:none; }}
  /* pill buttons in the MACRO type (IBM Plex Mono), chart blue, light blue and white */
  .etm-dir a {{ display:block; padding:7px 7px 6px; text-decoration:none; color:{LINK_BLUE};
    font:500 14px/1.25 "IBM Plex Mono",ui-monospace,monospace; letter-spacing:0;
    border:1.5px solid rgba(111,168,255,.55); border-radius:999px; transition:border-color .15s,color .15s,background .15s; }}
  .etm-dir a:hover {{ color:#fff; border-color:#a9cbff; background:rgba(111,168,255,.12); }}
  .etm-dir a[aria-current="page"] {{ color:{NAVY}; background:#fff; border-color:#fff; }}
  .etm-dir a.soon {{ opacity:.45; }}
  @media (max-width:860px) {{ .etm-mast {{ padding:20px 22px; gap:18px; }} .etm-title {{ font-size:32px; }}
    .etm-chart {{ height:48px; }} .etm-fact {{ display:none; }} .etm-dir a {{ font-size:13px; padding:6px 11px 5px; }} }}
  @media (max-width:560px) {{ .etm-title {{ font-size:26px; white-space:normal; }} .etm-chart {{ display:none; }} }}
</style>
{mast_open}<span class="etm-title">{title_html}</span><img class="etm-chart" src="{CHART_SRC}" alt="Two centuries of US inflation" title="Two centuries of U.S. inflation: annual inflation, 1825–2025"><div class="etm-fact" title="Source: {fsrc} ({furl})"><span class="k">Did you know?</span><span class="t">{fact}</span></div>{mast_close}""")


def page_menu(pages: list, current) -> None:
    """Horizontal page menu (only when the dashboard has more than one page)."""
    if len(pages) < 2:
        return
    titles = [p.title for p in pages]
    choice = st.pills("Page", titles, default=current.title, label_visibility="collapsed",
                      key=f"etm_pg_{current.url_path}")
    if choice and choice != current.title:
        st.switch_page(pages[titles.index(choice)])
