import streamlit as st

from chatbot import agent
from pathlib import Path


st.title("AI Chatbot")

st.write("Ask questions about Data Engineering and the Swedish job market.")

image_path = (
    Path(__file__).parent
    / "static"
    / "AI Chatbot Robot.png"
)

st.image(str(image_path), width=600)


if "messages" not in st.session_state:
    st.session_state.messages = []

if "message_history" not in st.session_state:
    st.session_state.message_history = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask me anything..."):
    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            result = agent.run_sync(
                prompt, 
                message_history=st.session_state.message_history,)
            st.session_state.message_history = result.all_messages()

            answer = result.output.answer
            st.markdown(answer)

    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )