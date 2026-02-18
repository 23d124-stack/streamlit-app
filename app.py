import streamlit as st

st.set_page_config(page_title="My Streamlit App", layout="centered")

st.title("Hello Streamlit 👋")
st.write("This is my first Streamlit app hosted on GitHub.")

name = st.text_input("What's your name?")
if name:
    st.success(f"Welcome, {name}!")
