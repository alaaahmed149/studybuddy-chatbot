from typing import List


from fastapi import FastAPI, Depends, Query
from app.db import get_db, Base, engine
from sqlalchemy.orm import Session

from app.models.chat_log import ChatLog
from app.models.topic import Topic
from app.models.schemas import TopicOut, ChatLogOut
from app.models.schemas import ChatRequest, ChatResponse

from app.services.retrieval import search_topics

from app.services.memory import get_recent_context
from app.services.chat_service import handle_chat

app = FastAPI()

@app.on_event("startup")
def on_startup():
    Base.metadata.create_all(bind=engine)

@app.get("/topics/search", response_model=List[TopicOut])
def topics_search(
    q: str = Query(..., min_length=2, description="Search Text"),
    limit: int = Query(5, ge=1, le=20), 
    db: Session = Depends(get_db)
):
    return search_topics(db=db, query=q, limit=limit)

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest, db: Session = Depends(get_db)):
    result = handle_chat(db=db, session_id=request.session_id, message=request.message)
    return ChatResponse(session_id=result["session_id"], response=result["response"])

@app.get("/logs/{session_id}", response_model=List[ChatLogOut])
def get_logs(
    session_id: str,
    limit: int = Query(5, ge=1, le=100),
    db: Session = Depends(get_db),
):
    return get_recent_context(session_id=session_id, db=db, limit=limit)

@app.get("/db-check")
def db_check(db: Session = Depends(get_db)):
    db.execute("SELECT 1")
    return {"status": "ok"}