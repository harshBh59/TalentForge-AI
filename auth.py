"""
Authentication for TalentForge AI.
Handles registration, login, logout and the Streamlit session-state
helpers every page uses to gate access.
"""

import bcrypt
import streamlit as st

import database as db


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
        st.warning("Please log in from the home page to access this section.")
        st.stop()


def require_role(*roles):
    require_login()
    user = current_user()
    if user["role"] not in roles:
        st.error(f"This page is restricted to: {', '.join(roles)}.")
        st.stop()


def render_auth_sidebar():
    """Small login / register / logout widget, call from app.py."""
    with st.sidebar:
        if is_authenticated():
            user = current_user()
            st.markdown(f"**Signed in as** {user['username']} ({user['role']})")
            if st.button("Log out"):
                logout_user()
                st.rerun()
        else:
            tab_login, tab_register = st.tabs(["Log in", "Register"])

            with tab_login:
                u = st.text_input("Username", key="login_username")
                p = st.text_input("Password", type="password", key="login_password")
                if st.button("Log in", key="login_btn"):
                    ok, msg = login_user(u, p)
                    st.success(msg) if ok else st.error(msg)
                    if ok:
                        st.rerun()

            with tab_register:
                ru = st.text_input("Username", key="reg_username")
                re = st.text_input("Email", key="reg_email")
                rp = st.text_input("Password", type="password", key="reg_password")
                rrole = st.selectbox("I am a", ["candidate", "recruiter"], key="reg_role")
                rname = st.text_input("Full name", key="reg_fullname")
                if st.button("Register", key="register_btn"):
                    ok, msg = register_user(ru, re, rp, rrole, rname)
                    st.success(msg) if ok else st.error(msg)
