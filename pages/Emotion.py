import streamlit as st

import database as db
from auth import require_login, current_user, render_auth_sidebar
from vision.emotion_detector import detect_emotion

st.set_page_config(page_title="Emotion - TalentForge AI", page_icon="🙂", layout="wide")
render_auth_sidebar()
require_login()

user = current_user()
st.title("🙂 Emotion Check")
st.caption(
    "Take a snapshot to check how confident and composed you look before an interview. "
    "Runs locally with FER — no image leaves your machine."
)

img = st.camera_input("Take a photo")

if img is not None:
    with st.spinner("Analyzing facial expression..."):
        result = detect_emotion(img.getvalue())

    if result["emotion"] is None:
        st.warning("No face detected — try again with better lighting and facing the camera.")
    else:
        db.save_emotion_log(user["id"], "webcam", result["emotion"], result["confidence"])

        st.success(f"Detected emotion: **{result['emotion'].title()}** "
                   f"({result['confidence'] * 100:.0f}% confidence)")

        st.markdown("**Full breakdown**")
        for emotion, score in sorted(result["all_scores"].items(), key=lambda x: -x[1]):
            st.progress(min(score, 1.0), text=f"{emotion.title()}: {score * 100:.0f}%")

        interview_relevant = {"happy", "neutral", "surprise"}
        if result["emotion"] not in interview_relevant:
            st.info(
                "For interviews, aim for a calm, neutral-to-positive expression. "
                "Try relaxing your shoulders and taking a breath before your next take."
            )

st.markdown("---")
st.markdown("### Recent history")

history = db.get_emotion_history(user["id"])
if history:
    for h in history[:10]:
        st.write(f"{h['emotion'].title()} — {h['confidence'] * 100:.0f}% — {h['created_at'][:19]}")
else:
    st.caption("No emotion checks yet.")
