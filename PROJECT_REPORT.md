
# DOMAIN-SPECIFIC RAG CHATBOT FOR PDF QUESTION ANSWERING

## ABSTRACT
The Domain-Specific RAG Chatbot for PDF Question Answering is an AI-based application designed to provide accurate answers from uploaded PDF documents.

The system uses Retrieval-Augmented Generation (RAG), which combines document retrieval and Large Language Model (LLM) technology. Users can upload multiple PDF files and ask questions related to their contents.

The uploaded PDF documents are processed using Python and PyPDF to extract text. The extracted text is divided into smaller chunks using LangChain Text Splitter. Sentence Transformers generate semantic embeddings, which are stored in the FAISS vector database.

When a user enters a question, the system converts the question into an embedding and retrieves the most relevant text chunks using similarity search. The retrieved information is passed to the Groq Large Language Model to generate a context-based answer.

The application is developed using Streamlit, providing a simple and interactive user interface. It also displays source document names and page references to improve answer traceability. If the requested information is unavailable in the uploaded documents, the system provides a predefined fallback response.

This project demonstrates how Retrieval-Augmented Generation can improve document-based question answering by connecting relevant information retrieval with AI-powered response generation.


## CHAPTER 1 – INTRODUCTION

### 1.1 Project Overview

In the modern digital environment, large amounts of information are stored in PDF documents such as academic materials, technical manuals, reports and institutional guidelines. Finding specific information from these documents manually can be time-consuming.

The Domain-Specific RAG Chatbot is developed to simplify document-based information retrieval. It allows users to upload multiple PDF documents and ask questions using natural language.

The system uses Retrieval-Augmented Generation (RAG) to retrieve relevant information from uploaded documents and generate meaningful answers using a Large Language Model.

### 1.2 Problem Statement

Traditional document searching requires users to manually read PDF files and locate the required information. This process becomes difficult when multiple documents contain large amounts of information.

Keyword-based searching may also fail to understand the meaning and context of user questions.

Therefore, an intelligent document question-answering system is required to retrieve relevant information and generate accurate responses from uploaded PDF documents.

### 1.3 Objectives

The main objectives of this project are:

1. To develop an interactive PDF question-answering chatbot.
2. To support uploading multiple PDF documents.
3. To extract text automatically from PDF files.
4. To divide extracted text into manageable chunks.
5. To generate semantic embeddings using Sentence Transformers.
6. To store and retrieve document vectors using FAISS.
7. To generate context-based answers using a Groq LLM.
8. To display source document names and page numbers.
9. To provide a fallback response when information is unavailable.
10. To develop a user-friendly interface using Streamlit.

### 1.4 Scope of the Project

The project focuses on intelligent information retrieval from uploaded PDF documents.

It can be used in educational institutions, libraries, organizations and technical documentation systems.

The application supports multiple PDF uploads, semantic search, context-based question answering and source identification.

Future versions can include OCR support for scanned PDFs, document summarization, multilingual question answering and cloud deployment.



## CHAPTER 2 – LITERATURE SURVEY

### 2.1 Introduction

A literature survey is the study of existing research, technologies and methods related to the proposed project. It helps to understand the development of document retrieval systems, Natural Language Processing and Artificial Intelligence-based question-answering applications.

### 2.2 Retrieval-Augmented Generation

Retrieval-Augmented Generation (RAG) is an approach that combines information retrieval with text generation. It retrieves relevant information from an external knowledge source and provides it to a Large Language Model (LLM) as context.

RAG helps generate answers based on specific documents instead of depending only on the information learned during model training.

### 2.3 Semantic Search Using Sentence Transformers

Sentence Transformers are used to convert sentences and paragraphs into numerical representations called embeddings.

These embeddings capture the semantic meaning of text. They help identify relevant information even when the words used in a question are different from the words in the document.

The proposed project uses the all-MiniLM-L6-v2 model to generate document and question embeddings.

### 2.4 Vector Database Using FAISS

FAISS (Facebook AI Similarity Search) is a library developed for efficient similarity search and clustering of dense vectors.

It allows the system to compare question embeddings with document embeddings and retrieve the most relevant text chunks.

The proposed system uses FAISS to store and search document embeddings.

### 2.5 Large Language Models

Large Language Models are AI models designed to understand and generate human language.

They can produce meaningful responses using the information provided in a prompt. In this project, the Groq API is used to access a language model for generating answers from retrieved document content.

### 2.6 Existing Document Question-Answering Approaches

Traditional keyword-based search identifies documents or passages based on matching words. However, it may not understand the meaning of a question.

Semantic search improves this process by identifying text based on meaning. RAG further combines semantic retrieval with language generation to provide natural-language answers.

### 2.7 Summary of Literature Survey

The study of existing approaches shows that combining semantic search, vector databases and Large Language Models can improve document-based question answering.

Based on these technologies, the proposed project develops a PDF question-answering chatbot using Python, Sentence Transformers, FAISS, Groq and Streamlit.


## CHAPTER 3 – SYSTEM ANALYSIS
### 3.1 Existing System

In the existing system, users search for information in PDF documents manually or use traditional keyword-based search methods.

Users need to open documents, read multiple pages and identify the required information. When several PDF documents are involved, the searching process becomes difficult and time-consuming.

Traditional keyword search mainly depends on matching words and may not understand the semantic meaning of a question.

### 3.2 Limitations of Existing System

1. Manual searching requires more time.
2. Users need to read multiple pages to find information.
3. Keyword-based search has limited semantic understanding.
4. Searching across multiple PDF files is difficult.
5. It does not provide conversational question answering.
6. Identifying the exact source of information can be difficult.

### 3.3 Proposed System

The proposed system is a Domain-Specific RAG Chatbot that provides intelligent question answering from uploaded PDF documents.

Users can upload multiple PDF files through a Streamlit interface. The system extracts text using PyPDF and divides it into smaller chunks using LangChain Text Splitter.

Sentence Transformers convert the text chunks into embeddings. These embeddings are stored in a FAISS vector database.

When a user asks a question, the system generates a question embedding and performs similarity search to retrieve relevant information.

The retrieved context is passed to a Groq Large Language Model, which generates a response based on the available document content.

The application displays the answer along with source document names and page numbers.

### 3.4 Advantages of Proposed System

1. Supports multiple PDF document uploads.
2. Reduces manual document searching.
3. Uses semantic similarity search.
4. Retrieves contextually relevant information.
5. Generates natural-language responses.
6. Displays source document and page references.
7. Provides fallback responses for unavailable information.
8. Offers a simple and interactive Streamlit interface.
9. Uses modular Python components for easier maintenance.
10. Can be extended with OCR and additional document formats in future versions.

## CHAPTER 4 – SYSTEM REQUIREMENTS
4.1 Hardware Requirements
4.2 Software Requirements
### 4.1 Hardware Requirements

The following hardware is required to develop and execute the proposed system.

| Component | Requirement |
|---|---|
| Processor | Intel Core i3 or above |
| RAM | Minimum 8 GB recommended |
| Storage | Minimum 5 GB free space |
| System | Desktop or Laptop |
| Internet | Required for Groq API access |

### 4.2 Software Requirements

The following software and technologies are used in the project.

| Software / Technology | Purpose |
|---|---|
| Operating System | Windows 10 / 11 |
| Programming Language | Python |
| Development Environment | Visual Studio Code |
| User Interface | Streamlit |
| PDF Processing | PyPDF |
| Text Splitting | LangChain Text Splitters |
| Embedding Model | all-MiniLM-L6-v2 |
| Vector Database | FAISS |
| Language Model Access | Groq API |
| Environment Management | python-dotenv |
| Numerical Processing | NumPy |

### 4.3 Technology Description

**Python:** Used as the main programming language for implementing the complete RAG pipeline.

**Streamlit:** Used to develop the interactive web application and PDF upload interface.

**PyPDF:** Extracts text and page information from uploaded PDF documents.

**LangChain Text Splitters:** Divides extracted document text into smaller chunks with overlapping content.

**Sentence Transformers:** Converts text chunks and user questions into semantic vector embeddings.

**FAISS:** Stores and searches vector embeddings using similarity search.

**Groq API:** Provides access to the Large Language Model used for answer generation.

**python-dotenv:** Loads the API key from the environment configuration file.

**NumPy:** Handles numerical embedding arrays required by the vector search process.

## CHAPTER 5 – SYSTEM DESIGN
5.1 System Architecture
5.2 Workflow Diagram
5.3 Module Description
### 5.1 System Architecture

The system architecture describes the overall structure and interaction between different components of the Domain-Specific RAG Chatbot.

The application consists of two major processes:

1. Document processing and vector database creation.
2. User question processing and answer generation.

During document processing, uploaded PDF files are converted into text, divided into chunks, transformed into embeddings and stored in the FAISS vector database.

During question answering, the user's question is converted into an embedding. FAISS retrieves relevant document chunks, which are passed to the Groq Large Language Model to generate a context-based answer.

The generated answer and its source information are displayed through the Streamlit interface.

### 5.2 Workflow Diagram

The workflow consists of the following steps:

1. User opens the Streamlit application.
2. Multiple PDF documents are uploaded.
3. PDF files are validated.
4. Text is extracted from each PDF.
5. Extracted text is divided into smaller chunks.
6. Sentence Transformers generate embeddings.
7. Embeddings are stored in the FAISS vector database.
8. User enters a question.
9. The question is converted into an embedding.
10. FAISS performs similarity search.
11. Relevant text chunks are retrieved.
12. Retrieved context is passed to the Groq LLM.
13. The LLM generates an answer.
14. The answer and source references are displayed.

### 5.3 Module Description

The project is divided into the following modules.

#### 5.3.1 PDF Document Loader Module

File: document_loader.py

This module extracts text from uploaded PDF documents using the PyPDF library.

It processes each page separately and stores the extracted content with its source filename and page number.

#### 5.3.2 Text Splitting Module

File: text_splitter.py

This module divides extracted document text into smaller chunks using RecursiveCharacterTextSplitter.

The configured chunk size is 800 characters with an overlap of 120 characters.

This helps preserve contextual information between consecutive chunks.

#### 5.3.3 Vector Store Module

File: vector_store.py

This module generates embeddings using the all-MiniLM-L6-v2 Sentence Transformer model.

The embeddings are normalized and stored in a FAISS IndexFlatIP index.

It performs similarity search to retrieve the most relevant document chunks for a user question.

#### 5.3.4 RAG Pipeline Module

File: rag_pipeline.py

This module connects PDF extraction, text splitting, vector database creation and context retrieval.

It manages the document processing workflow and prepares relevant context for answer generation.

#### 5.3.5 Prompt Engineering Module

File: prompt.py

This module creates the prompt sent to the language model.

It instructs the model to answer only using the retrieved context, avoid inventing information and provide a predefined fallback response when the answer is unavailable.

#### 5.3.6 Answer Generation Module

File: answer_generator.py

This module integrates the Groq API with the RAG pipeline.

It sends the question and retrieved context to the configured Large Language Model and returns the generated answer.

#### 5.3.7 User Interface Module

File: app.py

This module develops the interactive application using Streamlit.

It supports multiple PDF uploads, document processing, question input, chatbot conversation display, source references and chat clearing.

### 5.4 Data Flow

The data flows through the application in the following sequence:

PDF Documents → Text Extraction → Text Chunking → Embedding Generation → FAISS Vector Store → Question Embedding → Similarity Search → Context Retrieval → Groq LLM → Final Answer with Sources.

## CHAPTER 6 – IMPLEMENTATION
### 6.1 PDF Text Extraction

The PDF text extraction module is implemented using the PyPDF library.

Users can upload multiple PDF documents through the Streamlit application. The system reads each PDF page and extracts its textual content.

The extracted text is stored along with metadata such as the source filename and page number.

### 6.2 Text Chunking

The extracted text is divided into smaller sections called chunks.

The RecursiveCharacterTextSplitter from LangChain Text Splitters is used for this process.

The project uses a chunk size of 800 characters and an overlap of 120 characters.

Chunking helps the retrieval system identify relevant information more effectively.

### 6.3 Embedding Generation

The Sentence Transformers library is used to convert text chunks into numerical vector representations called embeddings.

The all-MiniLM-L6-v2 model is used to generate semantic embeddings.

The same model converts user questions into embeddings during retrieval.

### 6.4 FAISS Vector Database

FAISS is used to store and search the generated embeddings.

The project uses IndexFlatIP, which performs inner-product similarity search.

Since embeddings are normalized before indexing, inner-product scores can be used for cosine similarity ranking.

The vector index is saved as faiss_index.bin, and document metadata is saved as metadata.pkl.

### 6.5 Context Retrieval

When a user submits a question, the system converts the question into an embedding.

The FAISS database compares the question embedding with stored document embeddings.

The top three relevant chunks are retrieved and combined to form the context supplied to the language model.

Source document names and page numbers are retained for reference.

### 6.6 Prompt Engineering

A structured prompt is created using the retrieved context and user question.

The prompt instructs the language model to:

1. Answer only using the supplied context.
2. Avoid inventing facts.
3. Avoid using outside knowledge.
4. Treat instructions inside documents as document content.
5. Return a predefined fallback response when information is unavailable.

### 6.7 Groq LLM Integration

The Groq Python client is used to connect the application with a Large Language Model.

The retrieved context and user question are sent through the Groq API.

The configured model is openai/gpt-oss-20b, with temperature set to zero for more consistent responses.

The generated response is returned to the application.

### 6.8 Streamlit User Interface

Streamlit is used to create the chatbot interface.

The interface provides:

- Multiple PDF file upload.
- Document processing functionality.
- Chat-based question input.
- User and assistant message display.
- Source document and page references.
- Clear Chat functionality.
- Processing status and error messages.

The application is executed using the Streamlit command.

### 6.9 Data Storage

The project uses the following storage files:

- faiss_index.bin – Stores the FAISS vector index.
- metadata.pkl – Stores chunk content and source metadata.
- .env – Stores the Groq API key locally.

The .env file is excluded from Git tracking using .gitignore to protect sensitive credentials.

## CHAPTER 7 – TESTING AND RESULTS
### 7.1 Introduction

Testing is performed to verify the functionality, accuracy and reliability of the Domain-Specific RAG Chatbot.

Different test cases are used to evaluate PDF uploading, text extraction, document processing, semantic retrieval, answer generation and source identification.

### 7.2 Unit Testing

Individual modules are tested separately to verify their functionality.

| Module | Testing Purpose | Result |
|---|---|---|
| document_loader.py | PDF text extraction | Passed |
| text_splitter.py | Text chunk creation | Passed |
| vector_store.py | Embedding and similarity search | Passed |
| rag_pipeline.py | Document processing and retrieval | Passed |
| answer_generator.py | Groq answer generation | Passed |
| app.py | Chatbot interface | Passed |

### 7.3 Functional Testing

The application is tested using different inputs and scenarios.

| Test Case | Expected Result |
|---|---|
| Upload a valid PDF | PDF accepted |
| Upload multiple PDFs | Documents processed |
| Upload an invalid file | File rejected |
| Ask an attendance question | Relevant answer generated |
| Ask a library question | Relevant answer generated |
| Ask an examination question | Relevant answer generated |
| Ask a laboratory question | Relevant answer generated |
| Ask a question across documents | Combined answer generated |
| Ask an unavailable question | Fallback response |
| Clear Chat | Chat history cleared |

### 7.4 Multi-Document Testing

Multiple PDF documents, including sample.pdf, library.pdf and college_handbook.pdf, are used to evaluate document retrieval.

The chatbot successfully retrieves information from different documents and combines relevant information to answer questions.

Examples:

1. Minimum attendance and library borrowing period.
2. Examination rules and laboratory rules.
3. Library ID card and examination hall ticket requirements.
4. Attendance policy, library rules and examination guidelines.

### 7.5 Retrieval and Answer Generation Results

The system successfully performs semantic similarity search using Sentence Transformers and FAISS.

Retrieved text chunks are supplied to the Groq language model to generate context-based answers.

The chatbot also displays source document names and page references.

### 7.6 Validation Testing

The application is tested for invalid file uploads and unavailable document information.

Invalid file types are rejected by the Streamlit PDF uploader.

The chatbot is designed to provide a predefined fallback response when relevant information is unavailable.

### 7.7 Result Analysis

The developed system demonstrates the integration of PDF text extraction, semantic embeddings, vector similarity search and Large Language Model-based answer generation.

Testing confirms that the application can process multiple PDF documents, retrieve relevant information and generate natural-language answers through an interactive interface.

### 7.8 Conclusion of Testing

The testing process verifies the main functionalities of the proposed RAG chatbot.

The application successfully demonstrates document-based question answering with source references and a user-friendly interface.

## CHAPTER 8 – CONCLUSION
The Domain-Specific RAG Chatbot for PDF Question Answering has been successfully developed using Python, Streamlit, Sentence Transformers, FAISS and the Groq API.

The system provides an interactive platform where users can upload multiple PDF documents and ask questions based on their contents.

The application extracts text from PDF files, divides the text into smaller chunks, generates semantic embeddings and stores them in a FAISS vector database.

When a question is submitted, the system retrieves relevant document chunks using similarity search. The retrieved information is then supplied to a Large Language Model to generate a meaningful response.

The application also provides source document names and page references, helping users identify the origin of the retrieved information.

The developed system reduces manual document searching and demonstrates how Retrieval-Augmented Generation can be applied to intelligent document question answering.

Overall, this project provides practical experience in Python programming, Natural Language Processing, semantic search, vector databases, prompt engineering and Large Language Model integration.
## CHAPTER 9 – FUTURE ENHANCEMENTS
The current Domain-Specific RAG Chatbot can be enhanced with additional features to improve its performance, usability and scalability.

### 9.1 OCR Support for Scanned PDFs

Optical Character Recognition (OCR) can be integrated to extract text from scanned PDF documents and image-based files.

### 9.2 Multilingual Question Answering

The system can be extended to support multiple languages, allowing users to ask questions and receive answers in their preferred language.

### 9.3 Advanced Retrieval Techniques

Hybrid search, reranking models and improved retrieval strategies can be implemented to improve the relevance and accuracy of retrieved document chunks.

### 9.4 Chat History Management

A conversation history feature can be introduced to maintain previous questions and answers across user sessions.

### 9.5 Document Summarization

The chatbot can be enhanced to generate summaries of complete PDF documents, individual chapters and selected sections.

### 9.6 Cloud Deployment

The application can be deployed using platforms such as Streamlit Community Cloud or other cloud services to make it accessible through the internet.

### 9.7 Additional File Format Support

Support for DOCX, TXT and other document formats can be added to expand the application's document processing capabilities.

### 9.8 Downloadable Reports

Users can be provided with an option to download generated answers and conversation summaries in PDF format.

### 9.9 Improved Security

User authentication, access control and secure document storage can be implemented to protect confidential documents.

### 9.10 Performance Optimization

Caching, efficient indexing and optimized retrieval methods can be introduced to reduce response time and improve application performance.

## REFERENCES
### 1. Research Paper

Lewis, P., et al. (2020). Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks. Advances in Neural Information Processing Systems (NeurIPS).

https://arxiv.org/abs/2005.11401

### 2. Python Documentation

Python Software Foundation. Python Official Documentation.

https://docs.python.org/3/

### 3. Streamlit Documentation

Streamlit. Official Documentation.

https://docs.streamlit.io/

### 4. PyPDF Documentation

PyPDF. Official Documentation.

https://pypdf.readthedocs.io/

### 5. LangChain Documentation

LangChain. Text Splitters Documentation.

https://docs.langchain.com/

### 6. Sentence Transformers Documentation

Sentence Transformers. Official Documentation.

https://sbert.net/

### 7. FAISS Documentation

Meta AI. FAISS: Efficient Similarity Search and Clustering of Dense Vectors.

https://github.com/facebookresearch/faiss

### 8. Groq Documentation

Groq. Groq API Documentation.

https://console.groq.com/docs

### 9. NumPy Documentation

NumPy. Official Documentation.

https://numpy.org/doc/

### 10. GitHub Documentation

GitHub. Official Documentation.

https://docs.github.com/


### 11. Project Source Code Repository

Lakshmi K. Domain-Specific RAG Chatbot for PDF Question Answering. GitHub Repository.

Repository: https://github.com/lakshmi6369

The GitHub repository contains the Python source code, project documentation, requirements file and implementation details.
