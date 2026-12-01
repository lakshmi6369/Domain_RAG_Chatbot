
from document_loader import extract_text_from_pdf
from text_splitter import split_documents
from vector_store import create_vector_store, search_vector_store


def process_documents(uploaded_files):

    documents = extract_text_from_pdf(uploaded_files)

    if not documents:
        raise ValueError("No readable text found in the uploaded PDFs.")

    chunks = split_documents(documents)

    if not chunks:
        raise ValueError("No text chunks were created.")

    index, metadata = create_vector_store(chunks)

    return index, metadata, len(chunks)


def retrieve_context(question, index, metadata):

    results = search_vector_store(
        question,
        index,
        metadata,
        top_k=3
    )

    context = ""

    for result in results:

        context += (
            f"\nSource: {result['source']}\n"
            f"Page: {result['page']}\n"
            f"Content: {result['content']}\n"
        )

    return context, results
