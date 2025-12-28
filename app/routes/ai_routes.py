# app/routes/ai_routes.py
from fastapi import APIRouter, Depends
from datetime import datetime
from starlette.concurrency import run_in_threadpool

from app.db import get_db
from app.ai.llm import ask_ai
from app.models.ai_models import AIChat  # pydantic model

router = APIRouter(prefix="/ai", tags=["AI"])


@router.post("/ask", response_model=AIChat)
async def ask(payload: AIChat, db=Depends(get_db)):
    """
    Ask AI a question and store chat in MongoDB
    """

    # Sync LLM ko async-safe tarike se call
    answer = await run_in_threadpool(ask_ai, payload.question)

    chat = {
        "question": payload.question,
        "answer": answer,
        "created_at": datetime.utcnow()
    }

    await db.ai_chats.insert_one(chat)

    return chat


@router.get("/history")
async def history(limit: int = 20, db=Depends(get_db)):
    """
    Fetch latest AI chats
    """

    chats = await (
        db.ai_chats
        .find()
        .sort("created_at", -1)
        .limit(limit)
        .to_list(limit)
    )

    for c in chats:
        c["_id"] = str(c["_id"])

    return chats
