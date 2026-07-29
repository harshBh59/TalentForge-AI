"""
Custom visual theme for TalentForge AI: consistent colors, typography,
and reusable styled components (metric cards, section headers, badges)
so every page looks like part of one polished product instead of default
Streamlit gray boxes.

Usage: call apply_custom_theme() once near the top of every page, right
after st.set_page_config().
"""

from __future__ import annotations

import streamlit as st

# ---------------------------------------------------------------------------
# Design tokens
# ---------------------------------------------------------------------------

PRIMARY = "#4F46E5"        # indigo
PRIMARY_DARK = "#3730A3"
ACCENT = "#06B6D4"         # cyan
SUCCESS = "#16A34A"
WARNING = "#D97706"
DANGER = "#DC2626"

BG_CARD = "#F8FAFC"
BORDER = "#E2E8F0"
TEXT_MAIN = "#1E293B"
TEXT_MUTED = "#64748B"

# Sidebar now uses a light tint so text can be solid black/dark-slate
# with real contrast, instead of light text on a dark gradient.
SIDEBAR_BG_FROM = "#FFFFFF"
SIDEBAR_BG_TO = "#EEF2FF"
SIDEBAR_TEXT = "#0F172A"
SIDEBAR_ACTIVE_BG = f"{PRIMARY}1A"  # translucent indigo highlight

RADIUS_SM = "8px"
RADIUS_MD = "12px"
RADIUS_LG = "16px"
CARD_SHADOW = "0 1px 4px rgba(15, 23, 42, 0.06)"
CARD_SHADOW_HOVER = "0 8px 20px rgba(15, 23, 42, 0.10)"

SCORE_THRESHOLDS = (
    (85, SUCCESS, "Excellent"),
    (70, SUCCESS, "Strong"),
    (55, WARNING, "Developing"),
    (35, DANGER, "Needs work"),
    (0, DANGER, "Just getting started"),
)


def apply_custom_theme() -> None:
    st.markdown(
        f"""
        <style>
        html, body, [class*="css"] {{
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
        }}
        :root {{
            --tf-primary: {PRIMARY};
            --tf-accent: {ACCENT};
            --tf-radius-sm: {RADIUS_SM};
            --tf-radius-md: {RADIUS_MD};
            --tf-radius-lg: {RADIUS_LG};
        }}

        html, body, [class*="css"] {{
            font-family: 'Inter', sans-serif;
        }}

        /* ---------------- Sidebar ---------------- */
        section[data-testid="stSidebar"] {{
            background: linear-gradient(180deg, {SIDEBAR_BG_FROM} 0%, {SIDEBAR_BG_TO} 100%);
            border-right: 1px solid {BORDER};
        }}
        section[data-testid="stSidebar"] * {{
            color: {SIDEBAR_TEXT} !important;
        }}
        /* Plain, non-gradient headings inside the sidebar */
        section[data-testid="stSidebar"] h1,
        section[data-testid="stSidebar"] h2,
        section[data-testid="stSidebar"] h3 {{
            background: none;
            -webkit-background-clip: initial;
            background-clip: initial;
            -webkit-text-fill-color: initial;
            color: {SIDEBAR_TEXT} !important;
        }}
        section[data-testid="stSidebar"] .stButton>button {{
            background-color: white;
            border: 1px solid {BORDER};
            border-radius: var(--tf-radius-sm);
            font-weight: 600;
        }}
        section[data-testid="stSidebar"] .stButton>button:hover {{
            background-color: {SIDEBAR_ACTIVE_BG};
            border-color: {PRIMARY};
        }}
        section[data-testid="stSidebar"] div[data-baseweb="select"] > div,
        section[data-testid="stSidebar"] input,
        section[data-testid="stSidebar"] textarea {{
            background-color: white !important;
            border: 1px solid {BORDER} !important;
            border-radius: var(--tf-radius-sm) !important;
        }}
        section[data-testid="stSidebar"] label {{
            font-weight: 600;
        }}

        /* ---------------- Headings ---------------- */
        h1 {{
            font-weight: 800 !important;
            color: {PRIMARY}; /* fallback if gradient clip isn't supported */
            background: linear-gradient(90deg, {PRIMARY}, {ACCENT});
            -webkit-background-clip: text;
            background-clip: text;
            -webkit-text-fill-color: transparent;
        }}
        h2, h3 {{
            font-weight: 700 !important;
            color: {TEXT_MAIN};
        }}

        /* ---------------- Buttons ---------------- */
        .stButton>button {{
            border-radius: var(--tf-radius-md);
        }}
        .stButton>button[kind="primary"] {{
            background: linear-gradient(90deg, {PRIMARY}, {ACCENT});
            border: none;
            font-weight: 600;
            padding: 0.5rem 1.4rem;
            transition: transform 0.15s ease, box-shadow 0.15s ease;
        }}
        .stButton>button[kind="primary"]:hover {{
            transform: translateY(-1px);
            box-shadow: 0 6px 16px rgba(79, 70, 229, 0.35);
        }}
        .stButton>button:focus-visible {{
            outline: 2px solid {PRIMARY};
            outline-offset: 2px;
        }}

        /* ---------------- Metric widgets ---------------- */
        div[data-testid="stMetric"] {{
            background-color: {BG_CARD};
            border: 1px solid {BORDER};
            border-radius: var(--tf-radius-lg);
            padding: 1rem 1.2rem;
            box-shadow: {CARD_SHADOW};
        }}

        /* ---------------- Expander / Tabs / Progress ---------------- */
        .streamlit-expanderHeader {{
            border-radius: var(--tf-radius-sm);
            font-weight: 600;
        }}
        button[data-baseweb="tab"] {{
            font-weight: 600;
        }}
        div[data-testid="stProgress"] > div > div {{
            background: linear-gradient(90deg, {PRIMARY}, {ACCENT});
        }}

        /* ---------------- Custom components ---------------- */
        .tf-card {{
            background-color: white;
            border: 1px solid {BORDER};
            border-radius: var(--tf-radius-lg);
            padding: 1.25rem 1.5rem;
            box-shadow: {CARD_SHADOW};
            margin-bottom: 1rem;
            transition: box-shadow 0.15s ease, transform 0.15s ease;
        }}
        .tf-card:hover {{
            box-shadow: {CARD_SHADOW_HOVER};
            transform: translateY(-1px);
        }}
        .tf-badge {{
            display: inline-block;
            padding: 0.25rem 0.75rem;
            border-radius: 999px;
            font-size: 0.8rem;
            font-weight: 600;
            white-space: nowrap;
        }}
        .tf-divider {{
            border: none;
            border-top: 1px solid {BORDER};
            margin: 1.5rem 0;
        }}
        .tf-empty-state {{
            text-align: center;
            padding: 2.5rem 1rem;
            color: {TEXT_MUTED};
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )


# ---------------------------------------------------------------------------
# Score helpers
# ---------------------------------------------------------------------------

def score_badge_color(score: float) -> str:
    """Returns a hex color for a 0-100 score, used to color-code UI elements."""
    for threshold, color, _ in SCORE_THRESHOLDS:
        if score >= threshold:
            return color
    return DANGER


def score_label(score: float) -> str:
    for threshold, _, label in SCORE_THRESHOLDS:
        if score >= threshold:
            return label
    return "Just getting started"


# ---------------------------------------------------------------------------
# Reusable components
# ---------------------------------------------------------------------------

def render_score_card(title: str, score: float, subtitle: str = "", icon: str = "🎯") -> None:
    """A styled card showing a big score number, a color-coded badge, and a subtitle."""
    color = score_badge_color(score)
    label = score_label(score)
    st.markdown(
        f"""
        <div class="tf-card" style="border-left: 4px solid {color};">
            <div style="display:flex; justify-content:space-between; align-items:center; gap:1rem;">
                <div>
                    <div style="color:{TEXT_MUTED}; font-size:0.85rem; font-weight:600; text-transform:uppercase; letter-spacing:0.04em;">
                        {icon} {title}
                    </div>
                    <div style="font-size:2.2rem; font-weight:800; color:{TEXT_MAIN}; line-height:1.2;">
                        {score:.0f}<span style="font-size:1.1rem; color:{TEXT_MUTED};">/100</span>
                    </div>
                    {f'<div style="color:{TEXT_MUTED}; font-size:0.9rem; margin-top:0.2rem;">{subtitle}</div>' if subtitle else ''}
                </div>
                <div class="tf-badge" style="background-color:{color}22; color:{color};">
                    {label}
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_section_header(title: str, icon: str = "", caption: str = "") -> None:
    st.markdown(f"## {icon} {title}" if icon else f"## {title}")
    if caption:
        st.caption(caption)


def render_pill_list(items: list[str], color: str = PRIMARY) -> None:
    """Renders a list of strings as rounded pill badges (e.g. for skills)."""
    if not items:
        return
    pills_html = "".join(
        f'<span class="tf-badge" style="background-color:{color}18; color:{color}; margin:0.15rem;">{item}</span>'
        for item in items
    )
    st.markdown(f'<div>{pills_html}</div>', unsafe_allow_html=True)


def render_divider() -> None:
    """A subtle horizontal rule matching the theme, for separating page sections."""
    st.markdown('<hr class="tf-divider" />', unsafe_allow_html=True)


def render_empty_state(message: str, icon: str = "🗂️") -> None:
    """A centered placeholder for empty lists/tables (e.g. 'No candidates yet')."""
    st.markdown(
        f"""
        <div class="tf-empty-state">
            <div style="font-size:2rem;">{icon}</div>
            <div style="margin-top:0.5rem;">{message}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
