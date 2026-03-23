import streamlit as st
from model import chatbot

st.set_page_config(page_title="Sentiment Chatbot")

st.title("💬 Sentiment Aware Chatbot")

query = st.text_input("Enter your message:")

if st.button("Send"):
    if query:
        response, sentiment = chatbot(query)

        st.write(f"🧠 Sentiment: {sentiment}")
        st.write("### 🤖 Response:")
        st.write(response)