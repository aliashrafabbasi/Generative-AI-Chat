# app/ai/llm.py
from langchain_groq import ChatGroq
import os

# Ensure env loaded
from dotenv import load_dotenv
load_dotenv()

# Initialize LLM once (best practice)
llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0
)

def ask_ai(question: str) -> str:
    """
    Sync function to ask Groq LLM
    (called via threadpool in FastAPI)
    """
    response = llm.invoke(question)
    return response.content
