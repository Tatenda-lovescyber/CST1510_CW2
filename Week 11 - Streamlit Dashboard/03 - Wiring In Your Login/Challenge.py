import bcrypt 
import streamlit as st
if "registered" not in st.session_state:
    st.session_state.registered = {}

if "form_submitted" not in st.session_state:
    st.session_state.form_submitted = False

def register(username, password):
    if username in st.session_state.registered:
        return False
    st.session_state.registered[username] = bcrypt.hashpw(password.encode(), bcrypt.gensalt())
    return True



def login(username, password):
    hashed = st.session_state.registered.get(username)
    if hashed is None:
        return False
    return bcrypt.checkpw(password.encode(), hashed) 
   
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if st.session_state.logged_in:
    st.success("Welcome! This message in only for logged-in users")
    if st.button("Log out"):
        st.session_state.logged_in = False
        st.rerun()
    st.stop()

st.title("Register and log in")

if not st.session_state.form_submitted:
    with st.form("register_form"):
        new_name = st.text_input("Username")
        new_pass = st.text_input("Password", type="password")
        registered=st.form_submit_button("Register")

    if registered:
        if register(new_name, new_pass):
            st.session_state.registered = True   
            st.rerun()
        else:
            st.error("That username is already taken.")

with st.form("login_form"):
    username = st.text_input("Login username")
    password = st.text_input("Login password", type="password")
    login_submitted = st.form_submit_button("Log in")

if login_submitted:
    if login(username,password):
        st.session_state.logged_in = True
        st.rerun()
    else:
        st.error("Wrong username or password")