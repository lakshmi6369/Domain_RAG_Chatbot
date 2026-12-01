
from vector_store import create_vector_store, search_vector_store

print("Starting vector database test...")

sample_chunks = [
    {
        "content": "Python is a popular programming language.",
        "metadata": {"source": "sample.pdf", "page": 1}
    },
    {
        "content": "Machine learning uses data to train models.",
        "metadata": {"source": "sample.pdf", "page": 2}
    },
    {
        "content": "FAISS is used for efficient similarity search.",
        "metadata": {"source": "sample.pdf", "page": 3}
    }
]

print("Creating embeddings...")

index, metadata = create_vector_store(sample_chunks)

print("Searching for FAISS information...")

results = search_vector_store(
    "What is FAISS?",
    index,
    metadata,
    top_k=3
)

print("\nSearch Results:")

for result in results:
    print(result)

print("\nTEST COMPLETED SUCCESSFULLY!")
