
import streamlit as st
from rag_pipeline import process_documents, retrieve_context
from answer_generator import generate_answer

st.set_page_config(
    page_title="Domain RAG Chatbot",
    page_icon="📚",
    layout="wide"
)

st.title("📚 Domain-Specific RAG Chatbot")
st.write("Upload PDF documents and ask questions based on their content.")

if "index" not in st.session_state:
    st.session_state.index = None

if "metadata" not in st.session_state:
    st.session_state.metadata = None

if "messages" not in st.session_state:
    st.session_state.messages = []

with st.sidebar:
    st.header("Document Upload")

    uploaded_files = st.file_uploader(
        "Upload your PDF files",
        type=["pdf"],
        accept_multiple_files=True
    )

    if st.button("Process Documents", disabled=not uploaded_files):

        try:
            with st.spinner("Processing documents..."):
                index, metadata, chunk_count = process_documents(
                    uploaded_files
                )

            st.session_state.index = index
            st.session_state.metadata = metadata
            st.session_state.messages = []

            st.success("Documents processed successfully!")
            st.write("Total chunks:", chunk_count)

        except Exception as error:
            st.error(str(error))

    if st.session_state.index is not None:
        st.success("Documents are ready for questions.")

    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()

    if st.button("Reset Documents"):
        st.session_state.index = None
        st.session_state.metadata = None
        st.session_state.messages = []
        st.rerun()

if st.session_state.index is None:

    st.info("Please upload PDF documents and click Process Documents.")

else:

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

            if message.get("sources"):
                st.caption("Sources: " + ", ".join(message["sources"]))

    question = st.chat_input("Ask a question about your PDF documents")

    if question:

        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.markdown(question)

        with st.chat_message("assistant"):

            with st.spinner("Finding the answer..."):

                try:
                    context, results = retrieve_context(
                        question,
                        st.session_state.index,
                        st.session_state.metadata
                    )

                    if not results:
                        answer = "I could not find this information in the uploaded documents."
                    else:
                        answer = generate_answer(context, question)

                    sources = list(dict.fromkeys(
                        f"{result['source']} - Page {result['page']}"
                        for result in results
                    ))

                    st.markdown(answer)

                    if sources:
                        st.caption("Sources: " + ", ".join(sources))

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": answer,
                        "sources": sources
                    })

                except Exception as error:
                    st.error(f"Error generating answer: {error}")
