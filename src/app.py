import streamlit as st
from rag_pipeline import answer_question

st.set_page_config(
    page_title="Multi-PDF RAG Chatbot",
    page_icon="🤖",
)

st.title("🤖 Multi-PDF RAG Chatbot")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:

    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

question = st.chat_input("Ask a question...")

if question:

    st.session_state.messages.append({"role": "user", "content": question})

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            answer = answer_question(question)

            st.markdown(answer)

    st.session_state.messages.append({"role": "assistant", "content": answer})
