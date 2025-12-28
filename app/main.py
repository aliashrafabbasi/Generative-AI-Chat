from fastapi import FastAPI
from app.routes.ai_routes import router as ai_router

app = FastAPI(title="AI Backend API")
@app.get("/hello_AI")
async def hello():
    return {"message": "AI BACKEND WITH FAST API MONGODB AND LANGCHAIN THE MODEL ARE USING GROQ! "}

app.include_router(ai_router)


