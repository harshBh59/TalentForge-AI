import streamlit as st

from database import create_tables
from auth import render_auth_sidebar, is_authenticated, current_user
from config import APP_NAME
from utils.theme import apply_custom_theme

st.set_page_config(
    page_title=APP_NAME,
    page_icon="🧠",
    layout="wide",
)

apply_custom_theme()
create_tables()
render_auth_sidebar()

st.title("🧠 TalentForge AI")
st.subheader("AI Career Intelligence & Placement Readiness Platform")

if is_authenticated():
    user = current_user()
    st.success(f"Welcome back, {user['full_name'] or user['username']}! 🚀")

    st.markdown("### Get started")
    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("**📄 Resume**\n\nUpload and score your resume against role expectations.")
        st.markdown("**🛠️ Resume Builder**\n\nBuild a formatted resume from scratch and download it as .docx.")
        st.markdown("**🎤 Interview**\n\nPractice mock interview questions with instant feedback.")
        st.markdown("**🙂 Emotion**\n\nCheck how confident and composed you look on camera.")

    with col2:
        st.markdown("**🎙️ Voice**\n\nAnalyze your speaking pace and filler-word usage.")
        st.markdown("**💻 Coding**\n\nPractice coding problems in a sandboxed runner.")
        st.markdown("**📊 Dashboard**\n\nTrack your overall placement readiness over time.")

    with col3:
        if user["role"] in ("recruiter", "admin"):
            st.markdown("**🧑‍💼 Recruiter**\n\nPost jobs and review AI-ranked candidates.")
            st.markdown("**📈 Analytics**\n\nSee hiring funnel metrics across your job posts.")
        st.markdown("**👤 Profile**\n\nUpdate your target role and personal details.")

    st.info("Use the sidebar to navigate between pages.")
else:
    st.markdown(
        """
        Welcome to **TalentForge AI** — an AI-powered career readiness platform that helps you:

        - 📄 Get your resume parsed and scored against role expectations
        - 🛠️ Build a formatted resume from scratch and download it as .docx
        - 🎤 Practice mock interviews with instant relevance & tone scoring
        - 🙂 Check your on-camera presence with local emotion detection
        - 🎙️ Analyze your speaking pace and filler-word usage
        - 💻 Practice coding problems in a sandboxed runner
        - 📊 Track your overall placement readiness on one dashboard

        All AI features run on **local, open-source models** — nothing is sent to an
        external API.

        **Log in or register from the sidebar to get started.**
        """
    )

st.markdown("---")
st.caption("TalentForge AI — built with Streamlit, spaCy, HuggingFace Transformers, "
           "sentence-transformers, FER, and Whisper.")
        #    //python -m streamlit run app.py