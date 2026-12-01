
flowchart TD
    A[User] --> B[Streamlit Application]
    B --> C[Upload Multiple PDF Files]
    C --> D[document_loader.py]
    D --> E[Text Extraction]
    E --> F[text_splitter.py]
    F --> G[Text Chunks]
    G --> H[vector_store.py]
    H --> I[Sentence Transformer Embeddings]
    I --> J[FAISS Vector Database]

    K[User Question] --> L[rag_pipeline.py]
    J --> L
    L --> M[Relevant Context Retrieval]
    M --> N[prompt.py]
    N --> O[answer_generator.py]
    O --> P[Groq LLM]
    P --> Q[Generated Answer]
    Q --> R[Source Document and Page]
    R --> B
