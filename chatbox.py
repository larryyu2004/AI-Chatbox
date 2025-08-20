import streamlit as st
import ollama

client = ollama.Client(host="http://127.0.0.1:11434")

# init
if ("message" not in st.session_state):
    st.session_state["message"] = []

st.title("ChatBox")

st.divider()

prompt = st.chat_input("Please Enter Your Question")
if(prompt):
    st.session_state["message"].append({"role": "user", "content": prompt})
    for message in st.session_state["message"]:
        st.chat_message(message["role"]).markdown(message["content"])

    with st.spinner("Thinking..."):
        assistant_box = st.chat_message("assistant")
        placeholder = assistant_box.empty()

        streamed_text = ""  # accumulate tokens here

        for chunk in client.chat(
            model="deepseek-r1:7b", 
            messages=[{"role": "user", "content": prompt}],
            stream=True
        ):
            token = chunk["message"]["content"]
            streamed_text += token
            placeholder.markdown(streamed_text)  # update in real-time
            
        st.session_state["message"].append({"role": "assistant", "content": streamed_text})
