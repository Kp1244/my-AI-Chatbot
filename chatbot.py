import streamlit as st
from groq import Groq
from dotenv import load_dotenv
import os 

# તમારી નવી Groq Key અહીં મૂકો
load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

st.title("🤖 KRISH AI Chatbot")
st.write("Chat with AI — it remembers everything!")

# Memory initialize
if "messages" not in st.session_state:
    st.session_state["messages"] = []

# જૂના messages બતાવો
for msg in st.session_state["messages"]:
    if msg["role"] == "user":
        st.chat_message("user").write(msg["content"])
    else:
        st.chat_message("assistant").write(msg["content"])

# User input
user_input = st.chat_input("Type your question here...")

if user_input:

    # User message save અને show
    st.session_state["messages"].append({
        "role": "user",
        "content": user_input
    })
    st.chat_message("user").write(user_input)

    # Groq API call
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=st.session_state["messages"][-10:]
    )

    # AI reply save અને show
    ai_reply = response.choices[0].message.content
    st.session_state["messages"].append({
        "role": "assistant",
        "content": ai_reply
    })
    st.chat_message("assistant").write(ai_reply)
