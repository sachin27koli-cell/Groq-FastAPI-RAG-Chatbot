import os

from dotenv import load_dotenv
from groq import Groq

from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS


# Load environment variables
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not found in .env file")

client = Groq(api_key=api_key)


# Load FAISS vector store
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

vectorstore = FAISS.load_local(
    "vectorstore/faiss_index",
    embeddings,
    allow_dangerous_deserialization=True
)


# RAG chatbot function
def groq_rag(question: str):

    # Retrieve relevant documents
    documents = vectorstore.similarity_search(question, k=3)

    context = "\n\n".join(
        [doc.page_content for doc in documents]
    )

    # Create prompt using retrieved context
    system_prompt = """
    You are a helpful AI assistant.

    Answer the user's question using ONLY the provided context.

    If the answer is not available in the context,
    clearly say: "I don't have enough information in the provided documents."

    Do not make up information.
    """

    user_prompt = f"""
    Context:
    {context}

    Question:
    {question}

    Answer:
    """

    # Call Groq API
    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        temperature=0.2,
        max_tokens=500
    )

    return response.choices[0].message.content


# Test RAG chatbot
if __name__ == "__main__":

    questions = [
        "What is Generative AI?",
        "What is FAISS?",
        "What is FastAPI?",
        "What is the capital of India?"
    ]

    for question in questions:
        print("\nQuestion:", question)
        print("Answer:", groq_rag(question))

    print("\n========== RAG CHATBOT COMPLETED ==========")