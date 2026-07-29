"""
Shared presentation layer for TalentForge AI.

This module contains ONLY visual helpers — CSS injection and small markup
builders used by every page to keep a consistent, premium look. It holds
no business logic, no database access, and no ML/NLP calls.
"""

import streamlit as st

BRAND_NAME = "TalentForge AI"
BRAND_TAGLINE = "AI Career Intelligence & Placement Readiness Platform"


def inject_premium_theme() -> None:
    """Inject global CSS for a premium, professional look. Call once per page,
    right after st.set_page_config()."""

    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Inter:wght@400;500;600&display=swap');

        html, body, [class*="css"] {
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
        }

        h1, h2, h3, h4, .tf-hero-title, .tf-page-title {
            font-family: 'Plus Jakarta Sans', sans-serif !important;
            letter-spacing: -0.02em;
        }

        /* App background */
        .stApp {
            background:
                radial-gradient(1200px 600px at 10% -10%, rgba(124,106,242,0.16), transparent 60%),
                radial-gradient(1000px 500px at 100% 0%, rgba(56,189,248,0.10), transparent 55%),
                #0B0F19;
        }

        /* Sidebar */
        section[data-testid="stSidebar"] {
            background: linear-gradient(180deg, #121826 0%, #0D1220 100%);
            border-right: 1px solid rgba(255,255,255,0.06);
        }
        section[data-testid="stSidebar"] .stButton button {
            width: 100%;
        }

        /* Hide default chrome for a cleaner, branded shell */
        #MainMenu { visibility: hidden; }
        footer { visibility: hidden; }
        header[data-testid="stHeader"] { background: transparent; }

        /* ---------- Buttons ---------- */
        .stButton > button, .stDownloadButton > button, .stFormSubmitButton > button {
            border-radius: 10px;
            border: 1px solid rgba(124,106,242,0.35);
            background: linear-gradient(135deg, #7C6AF2 0%, #5B8DF7 100%);
            color: white;
            font-weight: 600;
            padding: 0.55rem 1.1rem;
            box-shadow: 0 4px 14px rgba(92, 79, 214, 0.25);
            transition: transform 0.15s ease, box-shadow 0.15s ease;
        }
        .stButton > button:hover, .stDownloadButton > button:hover, .stFormSubmitButton > button:hover {
            transform: translateY(-1px);
            box-shadow: 0 8px 20px rgba(92, 79, 214, 0.35);
            border-color: rgba(124,106,242,0.6);
            color: white;
        }
        .stButton > button[kind="secondary"] {
            background: rgba(255,255,255,0.04);
            border: 1px solid rgba(255,255,255,0.12);
            box-shadow: none;
        }

        /* ---------- Inputs ---------- */
        .stTextInput input, .stTextArea textarea, .stSelectbox div[data-baseweb="select"] > div,
        .stNumberInput input {
            background-color: rgba(255,255,255,0.03) !important;
            border: 1px solid rgba(255,255,255,0.10) !important;
            border-radius: 10px !important;
        }

        /* ---------- Tabs ---------- */
        .stTabs [data-baseweb="tab-list"] {
            gap: 4px;
            border-bottom: 1px solid rgba(255,255,255,0.08);
        }
        .stTabs [data-baseweb="tab"] {
            border-radius: 10px 10px 0 0;
            padding: 10px 18px;
            font-weight: 600;
            color: #A8AFC0;
        }
        .stTabs [aria-selected="true"] {
            background: rgba(124,106,242,0.12) !important;
            color: #C7BFFF !important;
        }

        /* ---------- Metrics ---------- */
        div[data-testid="stMetric"] {
            background: linear-gradient(180deg, rgba(255,255,255,0.045) 0%, rgba(255,255,255,0.02) 100%);
            border: 1px solid rgba(255,255,255,0.08);
            border-radius: 14px;
            padding: 16px 18px 12px 18px;
            box-shadow: 0 6px 18px rgba(0,0,0,0.18);
        }
        div[data-testid="stMetricLabel"] {
            color: #9AA3B5;
        }

        /* ---------- Expander ---------- */
        details {
            border: 1px solid rgba(255,255,255,0.08) !important;
            border-radius: 12px !important;
            background: rgba(255,255,255,0.02);
        }

        /* ---------- Alerts ---------- */
        div[data-testid="stAlert"] {
            border-radius: 12px;
            border: 1px solid rgba(255,255,255,0.08);
        }

        /* ---------- Dataframes ---------- */
        div[data-testid="stDataFrame"] {
            border: 1px solid rgba(255,255,255,0.08);
            border-radius: 12px;
            overflow: hidden;
        }

        /* ---------- File uploader / camera / audio ---------- */
        section[data-testid="stFileUploaderDropzone"], div[data-testid="stCameraInput"] {
            border-radius: 14px !important;
            border: 1.5px dashed rgba(124,106,242,0.45) !important;
            background: rgba(124,106,242,0.05) !important;
        }

        hr {
            border-color: rgba(255,255,255,0.08) !important;
        }

        /* ---------- Custom components ---------- */
        .tf-hero {
            padding: 34px 36px;
            border-radius: 20px;
            background: linear-gradient(135deg, rgba(124,106,242,0.16) 0%, rgba(56,189,248,0.08) 100%);
            border: 1px solid rgba(255,255,255,0.08);
            margin-bottom: 18px;
        }
        .tf-hero-eyebrow {
            display: inline-block;
            font-size: 12.5px;
            font-weight: 700;
            letter-spacing: 0.08em;
            text-transform: uppercase;
            color: #C7BFFF;
            background: rgba(124,106,242,0.15);
            border: 1px solid rgba(124,106,242,0.3);
            padding: 4px 12px;
            border-radius: 999px;
            margin-bottom: 14px;
        }
        .tf-hero-title {
            font-size: 2.1rem;
            font-weight: 800;
            color: #F4F5FA;
            margin: 0 0 6px 0;
        }
        .tf-hero-subtitle {
            font-size: 1.02rem;
            color: #AEB4C6;
            margin: 0;
        }

        .tf-page-header {
            display: flex;
            align-items: center;
            gap: 14px;
            margin-bottom: 4px;
        }
        .tf-page-icon {
            width: 46px; height: 46px;
            border-radius: 12px;
            display: flex; align-items: center; justify-content: center;
            font-size: 22px;
            background: linear-gradient(135deg, #7C6AF2 0%, #5B8DF7 100%);
            box-shadow: 0 6px 16px rgba(92,79,214,0.35);
        }
        .tf-page-title {
            font-size: 1.6rem;
            font-weight: 800;
            color: #F4F5FA;
            margin: 0;
        }
        .tf-page-subtitle {
            color: #9AA3B5;
            font-size: 0.95rem;
            margin: 2px 0 18px 62px;
        }

        .tf-section-title {
            font-size: 1.05rem;
            font-weight: 700;
            color: #DCE0EE;
            margin: 22px 0 10px 0;
            display: flex; align-items: center; gap: 8px;
        }
        .tf-section-title:before {
            content: "";
            width: 4px; height: 16px;
            background: linear-gradient(180deg, #7C6AF2, #5B8DF7);
            border-radius: 3px;
            display: inline-block;
        }

        .tf-card {
            background: rgba(255,255,255,0.03);
            border: 1px solid rgba(255,255,255,0.08);
            border-radius: 16px;
            padding: 20px 22px;
            height: 100%;
        }
        .tf-card-icon { font-size: 22px; margin-bottom: 8px; }
        .tf-card-title { font-weight: 700; color: #F0F1F7; margin-bottom: 4px; }
        .tf-card-desc { color: #9AA3B5; font-size: 0.9rem; line-height: 1.45; }

        .tf-badge {
            display: inline-block;
            font-size: 12px;
            font-weight: 600;
            padding: 3px 10px;
            border-radius: 999px;
            background: rgba(124,106,242,0.15);
            border: 1px solid rgba(124,106,242,0.3);
            color: #C7BFFF;
        }

        .tf-history-row {
            padding: 10px 14px;
            border-radius: 10px;
            background: rgba(255,255,255,0.025);
            border: 1px solid rgba(255,255,255,0.06);
            margin-bottom: 8px;
            font-size: 0.92rem;
            color: #C9CDDB;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_hero(eyebrow: str, title: str, subtitle: str) -> None:
    """Large hero banner used on the landing page."""
    st.markdown(
        f"""
        <div class="tf-hero">
            <span class="tf-hero-eyebrow">{eyebrow}</span>
            <div class="tf-hero-title">{title}</div>
            <p class="tf-hero-subtitle">{subtitle}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_page_header(icon: str, title: str, subtitle: str = "") -> None:
    """Consistent icon + title + subtitle header for every page."""
    st.markdown(
        f"""
        <div class="tf-page-header">
            <div class="tf-page-icon">{icon}</div>
            <div class="tf-page-title">{title}</div>
        </div>
        {f'<div class="tf-page-subtitle">{subtitle}</div>' if subtitle else '<div style="margin-bottom:14px;"></div>'}
        """,
        unsafe_allow_html=True,
    )


def render_section_title(text: str) -> None:
    st.markdown(f'<div class="tf-section-title">{text}</div>', unsafe_allow_html=True)


def render_feature_card(icon: str, title: str, desc: str) -> None:
    st.markdown(
        f"""
        <div class="tf-card">
            <div class="tf-card-icon">{icon}</div>
            <div class="tf-card-title">{title}</div>
            <div class="tf-card-desc">{desc}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_history_row(text: str) -> None:
    st.markdown(f'<div class="tf-history-row">{text}</div>', unsafe_allow_html=True)