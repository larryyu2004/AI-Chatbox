import streamlit as st
import time 

if("count" not in st.session_state):
    st.session_state["count"] = 1
if("message" not in st.session_state):
    st.session_state["message"] = []
st.title("Test Title")

st.divider()

prompt = st.chat_input("Please Enter Your Question")

if(prompt):
    st.session_state["message"].append({"role": "user", "content": prompt})
    
    for message in st.session_state["message"]:
        st.chat_message(message["role"]).markdown(message["content"])
    
    with st.spinner("Thinking"):
        time.sleep(1)
        res = f"idk, {st.session_state["count"]}"
        st.session_state["message"].append({"role": "assistant", "content": res})
        st.session_state["count"] += 1
        st.chat_message("assistant").markdown(res)
