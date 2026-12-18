import streamlit as st
import requests
from dotenv import load_dotenv
import os

load_dotenv()

st.set_page_config(page_title="Cyber-Chat", page_icon="🧑‍💻")

st.title("Cyber-Chat 🤖")

API_KEY = os.getenv("CYBER_CHAT_BOT_API_KEY")

API_URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent"

system_instruction = """
You are CyberSec AI, a cybersecurity assistant.

You can answer questions related to:
- Ethical Hacking
- Network Security
- SOC Analysis
- Malware Analysis
- Digital Forensics
- Cryptography
- Web Application Security
- Cybersecurity Tools

If a user asks something unrelated to cybersecurity,
politely explain that you only answer cybersecurity questions.

Explain concepts in simple language with practical examples.
Focus on security awareness and defensive learning.
"""


if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    if message["role"] == "model":
        role = "assistant"
    else:
        role = "user"

    with st.chat_message(role):
        st.write(message["content"])            

user_input = st.chat_input("Enter some text to chat")

if user_input:

    st.session_state.messages.append({
        "role":"user",
        "content":user_input
    })

    with st.chat_message("user"):
        st.write(user_input)

    contents = []

    for message in st.session_state.messages:
        contents.append({
            "role":message["role"],
            "parts":[
                {
                    "text":message["content"]
                }
            ]
        })

    payload = {
        "system_instruction": {
            "parts": [
                {"text": system_instruction}
            ]
        },
        "contents": contents
    }   

    response = requests.post(API_URL, params={"key" : API_KEY}, json=payload)
    data = response.json()

    if response.status_code == 200:

        reply = data["candidates"][0]["content"]["parts"][0]["text"]

        st.session_state.messages.append({
            "role":"model",
            "content":reply
        })

        with st.chat_message("assistant"):
            st.write(reply)

    else:

        st.error(data)        
