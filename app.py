import streamlit as st
from auth import register_user, login_user
from donation import show_qr_and_form
from email_utils import send_confirmation_email

st.set_page_config(page_title="Carbon App", layout="wide")
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    choice = st.sidebar.selectbox("Menu", ["Login", "Register"])
    if choice == "Login":
        st.subheader("Login")
        u = st.text_input("Username")
        p = st.text_input("Password", type="password")
        if st.button("Login"):
            valid, user = login_user(u, p)
            if valid:
                st.session_state.logged_in = True
                st.success(f"Welcome, {u}!")
            else:
                st.error(user)
    else:
        st.subheader("Register")
        u = st.text_input("New Username", key="reg_user")
        e = st.text_input("Email", key="reg_email")
        p = st.text_input("Password", type="password", key="reg_pw")
        if st.button("Register"):
            ok, msg = register_user(u, p, e)
            st.success(msg) if ok else st.error(msg)
else:
    st.sidebar.button("Logout", on_click=lambda: st.session_state.clear())

    st.subheader("Donate to Offset Carbon")
    name, email, amount = show_qr_and_form()
    if name:
        sent = send_confirmation_email(email, name, amount)
        if sent:
            st.success("Confirmation email sent!")
        else:
            st.warning("Donation recorded, but email failed.")

