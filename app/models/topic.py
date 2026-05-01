from sqlalchemy import Column, Integer, String, Text
from app.db import Base

class Topic(Base):
    __tablename__ = "topics"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    topic = Column(String(225), nullable=False)
    subject = Column(String(225), nullable=False)
    level = Column(String(225), nullable=False)
    summary = Column(Text, nullable=False)
    keywords = Column(Text, nullable=False)