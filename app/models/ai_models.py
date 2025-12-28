from pydantic import BaseModel

from datetime import datetime

def ai_chat_model(question:str,answer:str):
    return{
        "question":question,
        "answer":answer,
        "created_at":datetime
    }
# app/models/ai_models.py

class ai_chat_model(BaseModel):
    question: str




class AIChat(BaseModel):
    question: str
    answer: str | None = None
    created_at: datetime | None = None
