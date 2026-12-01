
flowchart TD
    A([Start]) --> B[Open RAG Chatbot]
    B --> C[Upload PDF Documents]
    C --> D[Validate PDF Files]
    D --> E[Extract PDF Text]
    E --> F[Split Text into Chunks]
    F --> G[Generate Embeddings]
    G --> H[Store Vectors in FAISS]
    H --> I[Enter User Question]
    I --> J[Convert Question into Embedding]
    J --> K[Similarity Search]
    K --> L[Retrieve Relevant Chunks]
    L --> M{Information Available?}
    M -->|Yes| N[Send Context to Groq LLM]
    N --> O[Generate Answer]
    O --> P[Display Answer with Sources]
    M -->|No| Q[Display Fallback Response]
    P --> R([End])
    Q --> R
