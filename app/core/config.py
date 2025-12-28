# config.py

from dotenv import load_dotenv # type: ignore
import os
from pydantic_settings import BaseSettings # type: ignore
load_dotenv()

GROQ_API_KEY =os.getenv("GROQ_API_KEY") 


class Settings(BaseSettings):
    MONGODB_URI:str

    class Config:
        env_file = ".env"

settings =Settings()