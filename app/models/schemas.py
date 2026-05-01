from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import Optional

class TopicOut(BaseModel):
    id: int
    topic: str
    subject: str
    level: str 
    summary: str
    keywords: str 
    model_config = ConfigDict(from_attributes=True)

class ChatRequest(BaseModel): 
    session_id: str
    message: str
    model_config = ConfigDict(from_attributes=True)

class ChatResponse(BaseModel):
    session_id: str
    response: str    
    model_config = ConfigDict(from_attributes=True)

class ChatLogOut(BaseModel):
    id: int
    session_id: str
    user_message: str
    bot_response: str
    created_at: datetime
    latency_ms: Optional[int] = None
    model_config = ConfigDict(from_attributes=True)
    