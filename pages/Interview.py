import random

import streamlit as st

import database as db
from auth import require_login, current_user, render_auth_sidebar
from nlp.interview_qa import get_questions_for_role, evaluate_answer
from config import INTERVIEW_QUESTIONS
from utils.theme import apply_custom_theme, render_score_card, render_section_header
from theme import inject_theme, page_header, section_title, empty_state

st.set_page_config(page_title="Interview - TalentForge AI", page_icon="🎤", layout="wide")
inject_theme()
apply_custom_theme()
render_auth_sidebar()
require_login()

user = current_user()
page_header(
    "🎤", "Mock Interview Practice",
    "Answers are scored locally on relevance and tone — not sent to any external API.",
)

role = st.selectbox(
    "Interview track",
    list(INTERVIEW_QUESTIONS.keys()),
    index=list(INTERVIEW_QUESTIONS.keys()).index(user.get("target_role", "general"))
    if user.get("target_role") in INTERVIEW_QUESTIONS else 0,
)

if "current_question" not in st.session_state or st.session_state.get("interview_role") != role:
    st.session_state["current_question"] = random.choice(get_questions_for_role(role))
    st.session_state["interview_role"] = role

section_title("Question")
st.info(st.session_state["current_question"])

answer = st.text_area("Your answer", height=180, key="interview_answer")

col1, col2 = st.columns(2)
with col1:
    submit = st.button("Submit answer", type="primary", use_container_width=True)
with col2:
    next_q = st.button("🔀 Skip to a new question", use_container_width=True)

if next_q:
    st.session_state["current_question"] = random.choice(get_questions_for_role(role))
    st.rerun()

if submit:
    if not answer.strip():
        st.warning("Write an answer before submitting.")
    else:
        with st.spinner("Evaluating your answer..."):
            result = evaluate_answer(st.session_state["current_question"], answer)

        db.save_interview_result(
            user["id"], role, st.session_state["current_question"], answer,
            result["sentiment_label"], result["sentiment_score"],
            result["relevance_score"], result["overall_score"],
            result["specificity_score"], result["feedback"],
        )

        render_score_card("Overall score", result["overall_score"], icon="🎯")

        c1, c2, c3 = st.columns(3)
        c1.metric("Relevance", f"{result['relevance_score']}/100")
        c2.metric("Specificity", f"{result['specificity_score']}/100")
        c3.metric("Tone", result["sentiment_label"].title())

        st.markdown("**Coach feedback**")
        st.write(result["feedback"])

st.markdown("---")
section_title("Session history")

history = db.get_interview_history(user["id"])
if history:
    for h in history[:10]:
        st.write(
            f"**Q:** {h['question']}  \n"
            f"Score: {h['overall_score']}/100 · Tone: {h['sentiment_label']} · {h['created_at'][:19]}"
        )
else:
    st.caption("No interview sessions yet.")
