import streamlit as st

import database as db
from auth import require_login, current_user, render_auth_sidebar
from utils.helpers import extract_text_from_upload
from nlp.resume_parser import parse_resume
from ml.resume_scorer import score_resume

st.set_page_config(page_title="Resume - TalentForge AI", page_icon="📄", layout="wide")
render_auth_sidebar()
require_login()

user = current_user()
st.title("📄 Resume Analyzer")
st.caption("Upload a PDF, DOCX, or TXT resume. Parsing and scoring run locally.")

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

    db.save_resume(user["id"], uploaded_file.name, raw_text, parsed["skills"], score, feedback)

    st.success("Resume analyzed and saved.")

    col1, col2 = st.columns([1, 2])
    with col1:
        st.metric("Overall Score", f"{score}/100")
        st.markdown("**Detected contact info**")
        st.write(f"Name: {parsed['name'] or 'Not detected'}")
        st.write(f"Email: {parsed['email'] or 'Not detected'}")
        st.write(f"Phone: {parsed['phone'] or 'Not detected'}")

    with col2:
        st.markdown("**Feedback**")
        st.write(feedback)
        st.markdown("**Detected skills**")
        if parsed["skills"]:
            st.write(", ".join(parsed["skills"]))
        else:
            st.write("No recognized skills found.")

    with st.expander("View parsed sections"):
        for section, content in parsed["sections"].items():
            st.markdown(f"**{section.title()}**")
            st.text(content[:1000])

st.markdown("---")
st.markdown("### History")

resumes = db.get_resumes_by_user(user["id"])
if resumes:
    for r in resumes:
        st.write(f"📄 **{r['filename']}** — score {r['score']}/100 — {r['uploaded_at'][:19]}")
else:
    st.caption("No resumes uploaded yet.")
