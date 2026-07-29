import streamlit as st

from database import create_tables
from auth import render_auth_sidebar, is_authenticated, current_user
from config import APP_NAME
from theme import inject_theme, hero, section_title, chips

st.set_page_config(
    page_title=APP_NAME,
    page_icon="🧠",
    layout="wide",
)

inject_theme()

create_tables()
render_auth_sidebar()

hero(
    "🧠",
    "TalentForge AI",
    "AI Career Intelligence &amp; Placement Readiness Platform — parse, practice, and "
    "polish every part of your job search, powered entirely by local, open-source models.",
    badge="Career Intelligence Suite",
)

if is_authenticated():
    user = current_user()
    st.success(f"Welcome back, {user['full_name'] or user['username']}! 🚀")

    section_title("Get started")
    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(
            """
            <div class="tf-card">
                <div class="tf-card-icon">📄</div>
                <div class="tf-card-title">Resume</div>
                <div class="tf-card-desc">Upload and score your resume against role expectations.</div>
            </div>
            <div class="tf-card">
                <div class="tf-card-icon">🛠️</div>
                <div class="tf-card-title">Resume Builder</div>
                <div class="tf-card-desc">Build a formatted resume from scratch and download it as .docx.</div>
            </div>
            <div class="tf-card">
                <div class="tf-card-icon">🎤</div>
                <div class="tf-card-title">Interview</div>
                <div class="tf-card-desc">Practice mock interview questions with instant feedback.</div>
            </div>
            <div class="tf-card">
                <div class="tf-card-icon">🙂</div>
                <div class="tf-card-title">Emotion</div>
                <div class="tf-card-desc">Check how confident and composed you look on camera.</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col2:
        st.markdown(
            """
            <div class="tf-card">
                <div class="tf-card-icon">🎙️</div>
                <div class="tf-card-title">Voice</div>
                <div class="tf-card-desc">Analyze your speaking pace and filler-word usage.</div>
            </div>
            <div class="tf-card">
                <div class="tf-card-icon">💻</div>
                <div class="tf-card-title">Coding</div>
                <div class="tf-card-desc">Practice coding problems in a sandboxed runner.</div>
            </div>
            <div class="tf-card">
                <div class="tf-card-icon">📊</div>
                <div class="tf-card-title">Dashboard</div>
                <div class="tf-card-desc">Track your overall placement readiness over time.</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col3:
        if user["role"] in ("recruiter", "admin"):
            st.markdown(
                """
                <div class="tf-card">
                    <div class="tf-card-pill">Recruiter</div>
                    <div class="tf-card-icon">🧑‍💼</div>
                    <div class="tf-card-title">Recruiter</div>
                    <div class="tf-card-desc">Post jobs and review AI-ranked candidates.</div>
                </div>
                <div class="tf-card">
                    <div class="tf-card-pill">Recruiter</div>
                    <div class="tf-card-icon">📈</div>
                    <div class="tf-card-title">Analytics</div>
                    <div class="tf-card-desc">See hiring funnel metrics across your job posts.</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
        st.markdown(
            """
            <div class="tf-card">
                <div class="tf-card-icon">👤</div>
                <div class="tf-card-title">Profile</div>
                <div class="tf-card-desc">Update your target role and personal details.</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.info("Use the sidebar to navigate between pages.")
else:
    section_title("What you get")
    colA, colB = st.columns([1.3, 1])
    with colA:
        st.markdown(
            """
            <div class="tf-card">
                <div class="tf-card-desc" style="font-size:0.98rem; line-height:1.7;">
                Welcome to <b>TalentForge AI</b> — an AI-powered career readiness platform that helps you:
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        chips([
            "📄 Resume parsing &amp; scoring",
            "🛠️ Resume builder",
            "🎤 Mock interviews",
            "🙂 On-camera presence",
            "🎙️ Speech &amp; delivery",
            "💻 Coding practice",
            "📊 Readiness dashboard",
        ])
        st.markdown(
            """
            <div style="margin-top:0.9rem;" class="tf-history-sub">
            All AI features run on <b>local, open-source models</b> — nothing is sent to an
            external API.
            </div>
            """,
            unsafe_allow_html=True,
        )
    with colB:
        st.markdown(
            """
            <div class="tf-card" style="text-align:center;">
                <div class="tf-card-icon" style="font-size:2.4rem;">🔐</div>
                <div class="tf-card-title">Ready to start?</div>
                <div class="tf-card-desc">Log in or register to get started.</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.page_link("pages/0_🔐_Login.py", label="Log in / Register", icon="🔐", use_container_width=True)

st.markdown("---")
st.caption("TalentForge AI — built with Streamlit, spaCy, HuggingFace Transformers, "
           "sentence-transformers, FER, and Whisper.")