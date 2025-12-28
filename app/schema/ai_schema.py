from pydantic import BaseModel
from datetime import datetime

class AskRequest(BaseModel):
    question:str

class AskResponse(BaseModel):
    question:str
    answer:str

class HistoryResponse(BaseModel):
    question:str
    answer:str
    created_at:datetime
    