import streamlit as st
import time

st.title("Test")

st.write("Hello")

st.divider()

name = st.chat_input("Please Enter your name")
if(name):
    st.write(f"Hello, {name}")

with st.spinner("Thinking..."):
    time.sleep(5)
    st.write("Finish thinking")

st.chat_message("user").markdown("who r u")
st.chat_message("assistant").markdown("I am chat robot")