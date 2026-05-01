from datetime import datetime
from sqlalchemy.orm import Session
from app.models.chat_log import ChatLog

def get_recent_context(session_id: str, db: Session, limit: int = 5):
    rows = (
        db.query(ChatLog)
        .filter(ChatLog.session_id == session_id)
        .order_by(ChatLog.created_at.desc())
        .limit(limit)
        .all()
    )
    return list(reversed(rows))

def add_turn(session_id: str, user_message: str, bot_response: str, db: Session, latency_ms: int | None = None):
    chat_log = ChatLog(
        session_id=session_id, 
        user_message=user_message, 
        bot_response=bot_response,
        created_at=datetime.now(),
        latency_ms=latency_ms
    )    
    db.add(chat_log)
    db.commit()
    db.refresh(chat_log)
    return chat_log