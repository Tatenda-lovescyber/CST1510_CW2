import streamlit as st

st.title("Loading screen")
st.header("Welcome")
st.write("This app helps you pick a desert.")

count = st.slider("Price depending on the toppings you select", 0, 45, 100)
choice = st.selectbox("Desert type", ["Ice cream", "Cheesecake", "Trifle", "Tiramisu"])
choice2 = st.selectbox("Toppings", ["Cherries", "Apple slices", "Raspberries"])

st.write(f"You picked:{choice}, {choice2}")
st.write(f"Threshold is:{count}")

if "count" not  in st.session_state:
    st.session_state.count = 0

if st.button("User just entered"):
    st.session_state.count += 1

st.write("Users left:", st.session_state.count)

st.write("Thank you for coming please leave a review:)")