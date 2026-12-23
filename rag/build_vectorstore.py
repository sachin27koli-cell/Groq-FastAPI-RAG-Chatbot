import os

from langchain_community.document_loaders import (
    TextLoader,
    CSVLoader,
    PyPDFLoader
)
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS


# 1. Load documents
documents = []

documents.extend(
    TextLoader("data/sample_document.txt", encoding="utf-8").load()
)

documents.extend(
    TextLoader("data/sample_document.md", encoding="utf-8").load()
)

documents.extend(
    CSVLoader("data/sample_data.csv", encoding="utf-8").load()
)

documents.extend(
    PyPDFLoader("data/sample_document.pdf").load()
)

print("Total documents loaded:", len(documents))


# 2. Split documents into chunks
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

chunks = text_splitter.split_documents(documents)

print("Total chunks created:", len(chunks))


# 3. Create embeddings
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


# 4. Create FAISS vector store
vectorstore = FAISS.from_documents(chunks, embeddings)


# 5. Save vector store
os.makedirs("vectorstore", exist_ok=True)

vectorstore.save_local("vectorstore/faiss_index")

print("FAISS vector store created successfully!")