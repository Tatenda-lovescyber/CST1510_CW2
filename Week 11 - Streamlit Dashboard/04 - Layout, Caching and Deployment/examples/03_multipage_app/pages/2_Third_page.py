import streamlit as st

st.title("Third page")

#checking if visits exists and is above 0
if st.session_state.get("visits", 0) <= 0:
    st.warning("You need at least one visitor to view this page")
    st.stop() 

st.success(f"Welcome you have visited this page {st.session_state['visits']} time(s).")
st.write("here is what was being hidden") 
