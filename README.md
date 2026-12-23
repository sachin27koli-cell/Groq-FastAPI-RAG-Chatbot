
# Groq FastAPI RAG Chatbot

## Project Overview
This project is a document-based chatbot built using Groq API, FAISS, LangChain, and FastAPI.

It retrieves relevant information from documents and generates accurate answers using a Large Language Model.

## Technologies Used
- Python
- Groq API
- FastAPI
- LangChain
- FAISS
- Hugging Face Embeddings
- Pydantic
- Uvicorn

## Project Structure
```text
Groq_FastAPI_RAG_Project/
├── chatbot/
│   └── groq_chat.py
├── data/
│   ├── sample_document.txt
│   ├── sample_document.md
│   ├── sample_document.pdf
│   └── sample_data.csv
├── rag/
│   ├── build_vectorstore.py
│   └── rag_chain.py
├── vectorstore/
│   └── faiss_index/
├── main.py
├── create_pdf.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md

```

## Installation

1. Create a virtual environment.
2. Activate the virtual environment.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Add your Groq API key to `.env`:

```text
GROQ_API_KEY=your_api_key
```

## Build Vector Store

```bash
python rag/build_vectorstore.py
```

## Run RAG Chatbot

```bash
python rag/rag_chain.py
```

## Start FastAPI Server

```bash
uvicorn main:app --reload
```

## API Endpoints

### Health Check
GET `/health`

### Chat
POST `/chat`

Request:

```json
{
  "query": "What is Generative AI?"
}
```

Response:

```json
{
  "answer": "Generative AI creates new content such as text, images, audio, video, and code."
}
```

## API Documentation

Open:

http://127.0.0.1:8000/docs

## Key Features
- Fast responses using Groq API.
- Document retrieval using FAISS.
- Semantic search using embeddings.
- Context-based answers using RAG.
- FastAPI REST API integration.
- Request validation using Pydantic.
- Error handling and logging.

## Conclusion
This project demonstrates how to build a low-latency AI chatbot with document retrieval and expose it through a FastAPI backend.
## Observations

### 1. Why Groq is Used
Groq provides fast LLM inference, which helps applications generate responses with low latency.

### 2. Groq vs OpenAI Latency
Groq uses specialized inference hardware to deliver fast responses. OpenAI also provides powerful language models, but response speed depends on the selected model and infrastructure.

### 3. Benefits of API-First Architecture
- Easy integration with frontend applications.
- Reusable backend services.
- Better scalability.
- Easy testing through API endpoints.
- Separation between frontend and backend.

### 4. Project Conclusion
This project demonstrates a document-based AI chatbot using Groq, LangChain, FAISS, embeddings, RAG, and FastAPI. It provides context-based answers through REST API endpoints.