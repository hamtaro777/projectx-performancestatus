"""
Shared Theme Constants & Utilities - TopStepX Style

All dashboard components should import colors, layout helpers, and
formatting functions from this module to avoid duplication.
"""
import streamlit as st

# ── Color palette ────────────────────────────────────────────────
GREEN = "#00C853"
RED = "#FF5252"
BLUE = "#5B8DEF"
CARD_BG = "#1A1D2E"
CARD_BORDER = "#2A2D3E"
PAGE_BG = "#0D1117"
SIDEBAR_BG = "#151920"
GRID_COLOR = "#1E2235"
LABEL_COLOR = "#8A8D98"
VALUE_COLOR = "#FFFFFF"


# ── Formatting helpers ───────────────────────────────────────────

def pnl_color(value: float) -> str:
    """Return green for profit, red for loss."""
    return GREEN if value >= 0 else RED


def format_pnl(value: float) -> str:
    """Format a P&L value as a dollar string (e.g. '$1,234.56' or '-$500.00')."""
    if value >= 0:
        return f"${value:,.2f}"
    return f"-${abs(value):,.2f}"


# ── Streamlit helpers ────────────────────────────────────────────

def render_html(html: str):
    """Shorthand for st.markdown with unsafe_allow_html."""
    st.markdown(html, unsafe_allow_html=True)
