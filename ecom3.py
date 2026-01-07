import streamlit as st
import google.generativeai as genai

# DIRECT KEY (TEMPORARY)
genai.configure(api_key="AIzaSyBgbG-KF_kczAtr8B6tDJiFjGoN_VJWmiQ")

model = genai.GenerativeModel(
    "models/gemini-flash-latest",
    generation_config={"max_output_tokens": 200}
)

st.title("📦 E-commerce Return Assistant")

if "chat" not in st.session_state:
    st.session_state.chat = model.start_chat()

prompt = st.chat_input("Ask about returns, refunds, or replacements...")

if prompt:
    with st.chat_message("user"):
        st.write(prompt)

    with st.chat_message("assistant"):
        try:
            response = st.session_state.chat.send_message(prompt)
            reply = response.candidates[0].content.parts[0].text
            st.write(reply)
        except Exception:
            st.error("Rate limit reached. Please wait 1 minute and try again.")
