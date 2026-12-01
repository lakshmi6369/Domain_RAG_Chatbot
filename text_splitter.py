
from langchain_text_splitters import RecursiveCharacterTextSplitter


def split_documents(documents):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=120,
        separators=["\n\n", "\n", " ", ""]
    )

    chunks = []

    for document in documents:

        split_texts = splitter.split_text(
            document["content"]
        )

        for text in split_texts:

            chunks.append({
                "content": text,
                "metadata": document["metadata"]
            })

    return chunks
