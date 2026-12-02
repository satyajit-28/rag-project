import streamlit as st
from rag_pipeline import answer_question

st.set_page_config(
    page_title="Strict Citation Knowledge Assistant",
    page_icon="📚",
    layout="wide",
)

st.title("📚 Strict Citation Knowledge Assistant")

st.markdown("""
Ask questions about the indexed PDF documents.

Rules:
- Answers are generated only from the uploaded documents.
- Every answer should be grounded in retrieved context.
- If information is not available in the documents, the assistant will refuse to answer.
""")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:

    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

question = st.chat_input("Ask a question about your documents...")

if question:

    st.session_state.messages.append({"role": "user", "content": question})

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):

        with st.spinner("Searching documents and generating answer..."):

            try:
                answer = answer_question(question)

                st.markdown(answer)

            except Exception as error:

                answer = f"Error: {error}"

                st.error(answer)

    st.session_state.messages.append({"role": "assistant", "content": answer})

st.sidebar.title("Project Information")

st.sidebar.markdown("""
### Architecture

PDF Documents
→ Chunking
→ Embeddings (MiniLM)
→ FAISS Vector Store
→ Retrieval
→ Gemini
→ Final Answer

### Features

✅ Semantic Search

✅ Strict Citation Prompting

✅ Source Tracking

✅ Page Number References

✅ Hallucination Detection

✅ Refusal for Out-of-Scope Questions
""")
