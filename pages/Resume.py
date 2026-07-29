import streamlit as st

import database as db
from auth import require_login, current_user, render_auth_sidebar
from utils.helpers import extract_text_from_upload
from utils.theme import apply_custom_theme, render_score_card, render_section_header, render_pill_list
from nlp.resume_parser import parse_resume
from ml.resume_scorer import score_resume, score_breakdown

st.set_page_config(page_title="Resume - TalentForge AI", page_icon="📄", layout="wide")
apply_custom_theme()
render_auth_sidebar()
require_login()

user = current_user()
render_section_header("Resume Analyzer", "📄",
                       "Upload a PDF, DOCX, or TXT resume. Parsing and scoring run locally.")

uploaded_file = st.file_uploader("Upload your resume", type=["pdf", "docx", "txt"])

if uploaded_file is not None:
    with st.spinner("Extracting text..."):
        try:
            raw_text = extract_text_from_upload(uploaded_file)
        except ValueError as e:
            st.error(str(e))
            st.stop()

    if not raw_text.strip():
        st.error("Couldn't extract any text from that file — is it a scanned image?")
        st.stop()

    with st.spinner("Parsing with spaCy..."):
        parsed = parse_resume(raw_text)

    with st.spinner("Scoring..."):
        score, feedback = score_resume(parsed)
        breakdown = score_breakdown(parsed)

    db.save_resume(user["id"], uploaded_file.name, raw_text, parsed["skills"], score, feedback)

    st.success("Resume analyzed and saved.")

    render_score_card("Overall Score", score, subtitle=uploaded_file.name, icon="📄")

    col1, col2 = st.columns([1, 2])
    with col1:
        st.markdown("**Detected contact info**")
        st.write(f"Name: {parsed['name'] or 'Not detected'}")
        st.write(f"Email: {parsed['email'] or 'Not detected'}")
        st.write(f"Phone: {parsed['phone'] or 'Not detected'}")

        st.markdown("**Score breakdown**")
        for label, pct in breakdown.items():
            st.progress(min(pct / 100, 1.0), text=f"{label}: {pct:.0f}%")

    with col2:
        st.markdown("**Feedback**")
        st.write(feedback)
        st.markdown("**Detected skills**")
        render_pill_list(parsed["skills"])

    with st.expander("View parsed sections"):
        for section, content in parsed["sections"].items():
            st.markdown(f"**{section.title()}**")
            st.text(content[:1000])

st.markdown("---")
render_section_header("History", "🗂️")

resumes = db.get_resumes_by_user(user["id"])
if resumes:
    for r in resumes:
        st.write(f"📄 **{r['filename']}** — score {r['score']}/100 — {r['uploaded_at'][:19]}")
else:
    st.caption("No resumes uploaded yet.")