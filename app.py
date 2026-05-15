import streamlit as st
import os
import numpy as np
import ollama

from pypdf import PdfReader
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
from langchain_text_splitters import RecursiveCharacterTextSplitter

# PAGE TITLE
st.title("📚 PhD Research Assistant")

# LOAD EMBEDDING MODEL
embedding_model = SentenceTransformer('all-MiniLM-L6-v2')

# READ ALL PDFs
papers_folder = r"C:\Users\USER\Documents\Project_1\papers"

all_text = ""

for file_name in os.listdir(papers_folder):

    if file_name.endswith(".pdf"):

        file_path = os.path.join(papers_folder, file_name)

        reader = PdfReader(file_path)

        for page in reader.pages:

            extracted = page.extract_text()

            if extracted:
                all_text += extracted + "\n"

# SPLIT INTO CHUNKS
splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

chunks = splitter.split_text(all_text)

# CREATE EMBEDDINGS
chunk_embeddings = embedding_model.encode(chunks)

# USER INPUT
question = st.text_input("Ask your research question:")

# WHEN USER ASKS QUESTION
if question:

    # CREATE QUESTION EMBEDDING
    question_embedding = embedding_model.encode([question])

    # COMPARE SIMILARITIES
    similarities = cosine_similarity(
        question_embedding,
        chunk_embeddings
    )

    # GET TOP 3 CHUNKS
    top_k = 3

    top_indices = np.argsort(similarities[0])[-top_k:][::-1]

    # COMBINE CONTEXT
    retrieved_context = "\n\n".join(
        [chunks[idx] for idx in top_indices]
    )

    # CREATE PROMPT
    prompt = f"""
    Based on the following research paper content,
    answer the question clearly.

    Context:
    {retrieved_context}

    Question:
    {question}
    """

    # ASK PHI-3
    response = ollama.chat(
        model='phi3',
        messages=[
            {
                'role': 'user',
                'content': prompt
            }
        ]
    )

    # SHOW ANSWER
    st.subheader("AI Answer")

    st.write(response['message']['content'])