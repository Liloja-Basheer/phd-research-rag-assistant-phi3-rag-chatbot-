# PhD Research RAG Assistant

## Overview

PhD Research RAG Assistant is a local AI-powered research chatbot built using Phi-3, Ollama, Python, embeddings, semantic retrieval, and Streamlit.

The system is designed to read multiple research papers in PDF format, process their content, retrieve relevant sections based on user questions, and generate intelligent contextual answers using a locally running Large Language Model (LLM).

This project demonstrates practical implementation of:

* Retrieval-Augmented Generation (RAG)
* Embedding generation
* Semantic search
* Local LLM inference
* Streamlit chatbot UI
* Multi-document processing

---

# Features

* Upload and process multiple PDF research papers
* Automatic text extraction from PDFs
* Text chunking for efficient retrieval
* Embedding generation using Sentence Transformers
* Semantic similarity search using cosine similarity
* Context-aware answer generation using Phi-3
* Local inference using Ollama
* Streamlit-based chatbot interface
* Fully local execution without cloud APIs

---

# Technologies Used

## AI / LLM

* Phi-3
* Ollama
* Sentence Transformers

## Backend

* Python
* NumPy
* Scikit-learn
* LangChain Text Splitters
* PyPDF

## Frontend

* Streamlit

## Concepts Implemented

* RAG (Retrieval-Augmented Generation)
* Embeddings
* Semantic Search
* Vector Similarity
* Chunking
* Local LLM Inference

---

# Project Architecture

```text
PDF Research Papers
        ↓
Text Extraction
        ↓
Chunking
        ↓
Embedding Generation
        ↓
Vector Similarity Search
        ↓
Relevant Chunk Retrieval
        ↓
Phi-3 Response Generation
        ↓
Streamlit Chatbot UI
```

---

# How the System Works

## Step 1: PDF Processing

The system reads research papers using PyPDF and extracts text content from each page.

## Step 2: Chunking

Large text content is divided into smaller chunks using LangChain RecursiveCharacterTextSplitter.

## Step 3: Embedding Generation

Each chunk is converted into vector embeddings using Sentence Transformers.

## Step 4: Semantic Search

User questions are converted into embeddings and compared against chunk embeddings using cosine similarity.

## Step 5: Context Retrieval

The most relevant chunks are retrieved from the research documents.

## Step 6: LLM Response Generation

The retrieved context is passed to Phi-3 through Ollama for intelligent answer generation.

## Step 7: Streamlit UI

Responses are displayed through a web-based chatbot interface built with Streamlit.

---

# Installation

## Clone Repository

```bash
git clone https://github.com/Liloja-Basheer/phd-research-rag-assistant-phi3-rag-chatbot-.git
```

## Move into Project Folder

```bash
cd phd-research-rag-assistant-phi3-rag-chatbot-
```

## Create Virtual Environment

```bash
python -m venv venv
```

## Activate Environment

### Windows

```bash
venv\Scripts\activate
```

### Linux/Mac

```bash
source venv/bin/activate
```

## Install Requirements

```bash
pip install -r requirements.txt
```

---

# Install Ollama

Download and install Ollama:

[https://ollama.com](https://ollama.com)

---

# Pull Phi-3 Model

```bash
ollama pull phi3
```

---

# Run Streamlit Application

```bash
python -m streamlit run app.py
```

---

# Example Questions

* What datasets are used in the paper?
* Explain the proposed methodology.
* What are the performance metrics?
* Summarize the conclusion section.
* Compare intrusion detection techniques.

---

# Future Improvements

* Add FAISS or ChromaDB vector database
* Add multilingual support
* Add voice assistant integration
* Add PDF upload functionality
* Add AI agent capabilities
* Add research paper summarization
* Add citation generation
* Deploy application to cloud

---

# Learning Outcomes

This project helped in understanding:

* Retrieval-Augmented Generation (RAG)
* Embeddings and vector similarity
* Local LLM execution
* Semantic search systems
* Streamlit deployment
* Git and GitHub workflow
* AI application architecture
* Practical Generative AI implementation

---

# Author

Liloja Basheer

PhD Research Scholar

Advanced AI / Machine Learning / RAG Systems

---

# License

This project is intended for educational and research purposes.
