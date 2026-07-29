import streamlit as st

import database as db
from auth import require_role, current_user, render_auth_sidebar
from ml.job_matcher import rank_candidates

st.set_page_config(page_title="Recruiter - TalentForge AI", page_icon="🧑‍💼", layout="wide")
render_auth_sidebar()
require_role("recruiter", "admin")

user = current_user()
st.title("🧑‍💼 Recruiter Console")

tab_post, tab_manage = st.tabs(["Post a job", "Manage jobs & candidates"])

with tab_post:
    with st.form("job_form"):
        title = st.text_input("Job title")
        location = st.text_input("Location", value="Remote")
        description = st.text_area("Job description", height=200)
        submitted = st.form_submit_button("Post job")

        if submitted:
            if not title or not description:
                st.warning("Title and description are required.")
            else:
                db.create_job(user["id"], title, description, location)
                st.success("Job posted.")
                st.rerun()

with tab_manage:
    jobs = db.get_jobs_by_recruiter(user["id"])
    if not jobs:
        st.caption("You haven't posted any jobs yet.")
    else:
        job_titles = {f"{j['title']} ({j['id']})": j for j in jobs}
        selected_label = st.selectbox("Select a job", list(job_titles.keys()))
        job = job_titles[selected_label]

        st.markdown(f"**Location:** {job['location']}")
        st.markdown(f"**Description:**\n\n{job['description']}")

        st.markdown("---")
        st.markdown("### Applicants")

        applications = db.get_applications_for_job(job["id"])
        if not applications:
            st.caption("No applicants yet.")
        else:
            for app in applications:
                st.write(
                    f"**{app['full_name'] or app['username']}** — "
                    f"match score {app['match_score']}/100 — status: {app['status']}"
                )

        st.markdown("---")
        st.markdown("### Re-rank all candidates with resumes on file")

        if st.button("Run matching"):
            with st.spinner("Scoring all candidate resumes against this job..."):
                candidate_texts = {}
                with db.get_connection() as conn:
                    rows = conn.execute(
                        """SELECT resumes.user_id, resumes.raw_text
                           FROM resumes
                           INNER JOIN (
                               SELECT user_id, MAX(uploaded_at) AS latest
                               FROM resumes GROUP BY user_id
                           ) latest_r
                           ON resumes.user_id = latest_r.user_id
                           AND resumes.uploaded_at = latest_r.latest"""
                    ).fetchall()
                    for r in rows:
                        candidate_texts[r["user_id"]] = r["raw_text"]

                ranked = rank_candidates(job["description"], candidate_texts)

                for user_id, score in ranked:
                    db.apply_to_job(job["id"], user_id, score)

            st.success(f"Matched against {len(candidate_texts)} candidate resumes.")
            st.rerun()
