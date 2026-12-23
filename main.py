import logging

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from rag.rag_chain import groq_rag


# Configure logging
logging.basicConfig(level=logging.INFO)

# Create FastAPI application
app = FastAPI(
    title="Groq RAG Chatbot API",
    description="A document-based chatbot using Groq, FAISS and FastAPI",
    version="1.0.0"
)


# Request model
class ChatRequest(BaseModel):
    query: str = Field(..., min_length=1)


# Response model
class ChatResponse(BaseModel):
    answer: str


# Health check endpoint
@app.get("/health")
def health_check():
    return {"status": "healthy"}


# Chat endpoint
@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):

    try:
        answer = groq_rag(request.query)

        logging.info("Chat request processed successfully")

        return ChatResponse(answer=answer)

    except Exception:
        logging.exception("Error while processing chat request")

        raise HTTPException(
            status_code=500,
            detail="Unable to process chat request"
        )