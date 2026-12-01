
# Domain-Specific RAG Chatbot for PDF Question Answering

## Project Overview

The Domain-Specific RAG Chatbot is an AI-powered application that allows users to upload PDF documents and ask questions based on their content.

It uses Retrieval-Augmented Generation (RAG) to retrieve relevant information from uploaded documents and generate accurate, context-based answers.

## Key Features

- Upload multiple PDF documents.
- Extract text from PDF files.
- Split documents into smaller chunks.
- Generate semantic embeddings.
- Store embeddings using FAISS vector database.
- Retrieve relevant information using similarity search.
- Generate answers using Groq LLM.
- Display source document and page references.
- Provide a fallback response when information is unavailable.

## Technology Stack

- Python
- Streamlit
- PyPDF
- LangChain Text Splitters
- Sentence Transformers
- FAISS
- Groq API

## Project Workflow

1. Upload PDF documents.
2. Extract text from PDFs.
3. Split text into chunks.
4. Generate embeddings.
5. Store embeddings in FAISS.
6. Retrieve relevant chunks for user questions.
7. Generate answers using the Groq LLM.
8. Display answers with source information.

## Installation

Install dependencies:

    pip install -r requirements.txt

## Environment Configuration

Create a `.env` file and add your Groq API key:

    GROQ_API_KEY=your_groq_api_key

Never upload your `.env` file to GitHub.

## Run the Application

    streamlit run app.py

## Expected Output

The application allows users to interact with uploaded PDF documents through a question-answering interface.

## Future Enhancements

- Chat history management.
- Improved retrieval accuracy.
- Support for scanned PDFs using OCR.
- Document summarization.
- Downloadable answer reports.
- Cloud deployment.

## Author

Lakshmi K.

## Project Type

 Major Project 2
