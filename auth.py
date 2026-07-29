"""
Authentication for TalentForge AI.
Handles registration, login, logout and the Streamlit session-state
helpers every page uses to gate access.
"""

import bcrypt
import streamlit as st

import database as db
from theme import sidebar_brand, sidebar_user_card, sidebar_footer, safe_page_link


def hash_password(password: str) -> str:
    return bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")


def verify_password(password: str, password_hash: str) -> bool:
    try:
        return bcrypt.checkpw(password.encode("utf-8"), password_hash.encode("utf-8"))
    except ValueError:
        return False


def register_user(username, email, password, role="candidate", full_name=""):
    if db.get_user_by_username(username):
        return False, "Username already taken."
    if not username or not email or not password:
        return False, "All fields are required."
    if len(password) < 6:
        return False, "Password must be at least 6 characters."
    try:
        db.create_user(username, email, hash_password(password), role, full_name)
        return True, "Account created. Please log in."
    except Exception as e:
        return False, f"Could not create account: {e}"


def login_user(username, password):
    user = db.get_user_by_username(username)
    if not user:
        return False, "No account with that username."
    if not verify_password(password, user["password_hash"]):
        return False, "Incorrect password."
    st.session_state["user"] = user
    return True, "Logged in successfully."


def logout_user():
    st.session_state.pop("user", None)


def current_user():
    return st.session_state.get("user")


def is_authenticated() -> bool:
    return "user" in st.session_state


def require_login():
    """Call at the top of any page that needs a logged-in user."""
    if not is_authenticated():
        st.warning("Please log in to access this section.")
        safe_page_link("pages/0_🔐_Login.py", "Go to Login / Register", icon="🔐")
        st.stop()


def require_role(*roles):
    require_login()
    user = current_user()
    if user["role"] not in roles:
        st.error(f"This page is restricted to: {', '.join(roles)}.")
        st.stop()


def render_auth_sidebar():
    """Small sidebar widget: brand + user card / logout, or a CTA to the Login page."""
    with st.sidebar:
        sidebar_brand()

        if is_authenticated():
            user = current_user()
            sidebar_user_card(user["username"], user["role"], user.get("full_name", ""))
            if st.button("🚪 Log out", use_container_width=True):
                logout_user()
                st.rerun()
        else:
            st.markdown(
                '<div class="tf-sb-tagline">✨ Sign in to unlock every tool in the suite — '
                "resume scoring, mock interviews, voice &amp; emotion analysis, and more.</div>",
                unsafe_allow_html=True,
            )
            safe_page_link("pages/0_🔐_Login.py", "Log in / Register", icon="🔐", use_container_width=True)

        sidebar_footer()