
import os
from dotenv import load_dotenv
from groq import Groq

# Load environment variables
load_dotenv()

# Initialize Groq client
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not found in .env file")

client = Groq(api_key=api_key)


# Groq chatbot function
def groq_chat(prompt: str):

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "system",
                "content": "You are a helpful Generative AI assistant. Answer in simple language."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.7,
        max_tokens=500
    )

    return response.choices[0].message.content


# Test chatbot with multiple queries
if __name__ == "__main__":

    questions = [
        "What is Generative AI?",
        "What is LangChain?",
        "What are embeddings?"
    ]

    for question in questions:
        print("\nQuestion:", question)
        answer = groq_chat(question)
        print("Answer:", answer)

    print("\n========== GROQ CHATBOT COMPLETED ==========")
