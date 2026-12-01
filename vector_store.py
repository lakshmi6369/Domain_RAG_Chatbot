
import os
import pickle
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")


def create_vector_store(chunks):

    texts = [chunk["content"] for chunk in chunks]

    metadata = [
        {
            "content": chunk["content"],
            "source": chunk["metadata"]["source"],
            "page": chunk["metadata"]["page"]
        }
        for chunk in chunks
    ]

    embeddings = model.encode(
        texts,
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    embeddings = np.asarray(embeddings, dtype="float32")

    index = faiss.IndexFlatIP(embeddings.shape[1])
    index.add(embeddings)

    os.makedirs("vector_store", exist_ok=True)

    faiss.write_index(index, "vector_store/faiss_index.bin")

    with open("vector_store/metadata.pkl", "wb") as file:
        pickle.dump(metadata, file)

    print("Vector database created successfully!")

    return index, metadata


def search_vector_store(question, index, metadata, top_k=3):

    question_embedding = model.encode(
        [question],
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    question_embedding = np.asarray(
        question_embedding,
        dtype="float32"
    )

    top_k = min(top_k, index.ntotal)

    scores, indices = index.search(question_embedding, top_k)

    results = []

    for score, idx in zip(scores[0], indices[0]):

        if idx == -1:
            continue

        results.append({
            "content": metadata[idx]["content"],
            "source": metadata[idx]["source"],
            "page": metadata[idx]["page"],
            "score": float(score)
        })

    return results
