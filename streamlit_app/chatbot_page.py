import streamlit as st

from chatbot import agent

st.title("AI Chatbot")

st.write("Ask questions about Data Engineering and the Swedish job market.")

if "messages" not in st.session_state:
    st.session_state.messages = []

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
            result = agent.run_sync(prompt)
            answer = result.output.answer
            st.markdown(answer)

    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )