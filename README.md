# AI Document Assistant (RAG + LLM)

## Overview

AI Document Assistant is a Retrieval-Augmented Generation (RAG) application that allows users to upload PDF documents and ask questions based on the uploaded content.

The system extracts text from PDFs, converts the content into embeddings, stores them in a FAISS vector database, retrieves relevant chunks using similarity search, and generates answers using a Large Language Model (LLM).

If the requested information is not found in the uploaded document, the application automatically falls back to the LLM's general knowledge.

---

## Features

* PDF Upload
* Document Processing
* Text Chunking
* Embedding Generation
* FAISS Vector Database
* Semantic Search
* Retrieval-Augmented Generation (RAG)
* OpenRouter LLM Integration
* LLM Fallback Mechanism
* React Frontend
* FastAPI Backend

---

## Architecture

```text
User
 ↓
React Frontend
 ↓
FastAPI Backend
 ↓
PDF Upload
 ↓
PyPDFLoader
 ↓
Text Chunking
 ↓
Embeddings (MiniLM)
 ↓
FAISS Vector Database
 ↓
Similarity Search
 ↓
OpenRouter LLM
 ↓
Response
```

---

## Tech Stack

### Frontend

* React.js
* Vite
* CSS

### Backend

* Python
* FastAPI

### AI / Machine Learning

* LangChain
* Sentence Transformers
* HuggingFace Embeddings
* FAISS
* OpenRouter
* Llama 3.3 70B

### Tools

* Git
* GitHub
* VS Code

---

## Problem Statement

Large Language Models cannot directly access the contents of private PDFs uploaded by users.

This project solves that problem using Retrieval-Augmented Generation (RAG).

Instead of sending the entire document to the LLM, the application retrieves only the most relevant content from the document and provides it as context to the model.

This approach:

* Improves accuracy
* Reduces hallucinations
* Reduces token usage
* Improves response speed

---

## Project Workflow

### Step 1: Upload PDF

Users upload a PDF document through the React frontend.

### Step 2: Extract Text

PyPDFLoader extracts text from the uploaded PDF.

### Step 3: Chunking

The document is split into smaller chunks using:

```python
chunk_size = 500
chunk_overlap = 50
```

### Step 4: Generate Embeddings

Sentence Transformers converts text chunks into numerical vectors.

Model Used:

```text
sentence-transformers/all-MiniLM-L6-v2
```

### Step 5: Store in FAISS

The generated vectors are stored in a FAISS vector database.

### Step 6: Ask Questions

Users ask questions through the chat interface.

### Step 7: Similarity Search

The question is converted into an embedding and compared against document vectors.

Top matching chunks are retrieved.

### Step 8: LLM Response

Retrieved context is passed to Llama 3.3 through OpenRouter.

The LLM generates the final answer.

### Step 9: Fallback

If relevant context is not found:

```text
Question → LLM
```

The model answers using its general knowledge.

---

## Why RAG?

Benefits of RAG:

* Better Accuracy
* Reduced Hallucination
* No Fine-Tuning Required
* Easy Knowledge Updates
* Lower Cost

---

## Why FAISS?

FAISS (Facebook AI Similarity Search) is used because:

* Fast vector search
* Lightweight
* Open source
* Efficient similarity matching
* Easy integration with LangChain

---

## Why Embeddings?

Embeddings convert text into vectors.

Example:

```text
What is AI?
```

and

```text
What is Artificial Intelligence?
```

produce similar embeddings because they have similar meanings.

This enables semantic search.

---

## Folder Structure

```text
ai-document-assistant/
│
├── frontend/
│   ├── src/
│   ├── public/
│   ├── package.json
│   └── vite.config.js
│
├── backend/
│   ├── app.py
│   ├── rag.py
│   ├── requirements.txt
│   ├── documents/
│   └── faiss_index/
│
├── screenshots/
│   ├── upload.png
│   ├── chat.png
│   └── result.png
│
└── README.md
```

---

## API Endpoints

### Upload PDF

```http
POST /upload
```

Uploads a PDF and creates the vector database.

---

### Ask Question

```http
GET /ask?question=your_question
```

Returns answers from:

* PDF Context
* LLM Fallback

---

## Sample Questions

### Document Questions

```text
What is Machine Learning?
```

```text
Explain Gradient Descent.
```

```text
What are Neural Networks?
```

### LLM Fallback Questions

```text
What is Docker?
```

```text
Who is Narendra Modi?
```

```text
What is Kubernetes?
```

---

## Future Enhancements

* Multi-PDF Support
* Chat History
* Conversation Memory
* Source Citations
* PDF Summarization
* Flashcard Generation
* Quiz Generation
* Voice Assistant
* Pinecone Integration
* Cloud Deployment
* Authentication System

---

## Interview Highlights

This project demonstrates:

* Generative AI
* Retrieval-Augmented Generation (RAG)
* Vector Databases
* Embeddings
* Semantic Search
* LangChain
* LLM Integration
* FastAPI Development
* React Development
* Full Stack AI Engineering

---

## Author

Teja Chavidisetty

AI Engineer | Full Stack Developer | MERN Stack Developer

GitHub:
https://github.com/chavidisettyteja
