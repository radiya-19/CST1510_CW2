
import streamlit as st

from app_model.db import connect_database
from app_model.schema import create_user_table
from app_model.session import init_session, log_in, log_out
from app_model.users import get_user, login_user, register_user

st.set_page_config(page_title="CST1510 Data App", layout="wide")

init_session()

conn = connect_database()
create_user_table(conn)

# App heading
st.title("📊 COVID-19 Data Analysis App")
st.markdown(
    "Welcome! Explore COVID-19 data, view statistics, manage records "
    "and ask questions using AI."
)

st.info("Use the menu on the left to explore the application.")

if st.session_state["logged_in"]:

    st.success(f"Welcome, {st.session_state['username']}!")

    st.write("You can now access:")
    st.markdown("""
    - **Data:** Browse and search COVID-19 records📈.
    - **Dashboard:** View statistics and charts 📉.
    - **Manage:** Add, update and delete records 💻.
    - **Ask AI:** Ask questions about the dataset 🤖.
    """)
    st.write("**Overview**")
    st.markdown(""" The COVID-19 Data Analysis App is a multipage web application developed using Streamlit.
    It provides country-wise COVID-19 information, including reported cases, deaths and population. 
    Users can register and log in, explore and manage records, view interactive dashboards and visualisations,and use the AI feature to ask questions about the dataset.
    """)

    if st.button("Log out"):
        log_out()
        st.rerun()

else:

    login_tab, register_tab = st.tabs(["Log in", "Register"])

    with login_tab:
        st.subheader("Login to your account")

        with st.form("login_form"):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            submitted = st.form_submit_button("Log in")

        if submitted:
            ok, message = login_user(conn, username, password)

            if ok:
                user = get_user(conn, username.strip())
                log_in(user[1], user[3])
                st.rerun()
            else:
                st.error(message)

    with register_tab:
        st.subheader("Create a new account")

        with st.form("register_form"):
            new_name = st.text_input("Choose a username")
            new_password = st.text_input("Choose a password", type="password")
            confirm = st.text_input("Confirm password", type="password")
            registered = st.form_submit_button("Register")

        if registered:
            if new_password != confirm:
                st.error("Passwords do not match.")
            else:
                ok, message = register_user(conn, new_name, new_password)

                if ok:
                    st.success(message)
                else:
                    st.error(message)

conn.close()