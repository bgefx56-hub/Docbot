import streamlit as st
from openai import OpenAI

st.set_page_config(page_title="ChatBot", page_icon="🤖")
st.title("🤖 ChatBot")
st.caption("Ask me anything. One Conversation.")

client = OpenAI(
        api_key=st.secrets["GROQ_API_KEY"],
            base_url="https://api.groq.com/openai/v1"
            )


if "messages" not in st.session_state:
    st.session_state.messages = []

for m in st.session_state.messages: 
        with st.chat_message(m["role"]):
                st.write(m["content"])

if prompt := st.chat_input("Type your message..."):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
                st.write(prompt)

        reply = client.chat.completions.create(
                                            model="openai/gpt-oss-20b",
                                                    messages=st.session_state.messages,
                                                        ).choices[0].message.content

        with st.chat_message("assistant"):
                st.write(reply)
        st.session_state.messages.append({"role": "assistant", "content": reply})