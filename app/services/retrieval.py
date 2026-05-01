from sqlalchemy import or_
from sqlalchemy.orm import Session
from app.models.topic import Topic

def search_topics(db: Session, query: str, limit: int = 5):
    q = f"%{query.strip()}%"
    return (
        db.query(Topic)
        .filter(
            or_(
                Topic.topic.like(q),
                Topic.subject.like(q),
                Topic.keywords.like(q),
                Topic.summary.like(q),
            )
        )
        .limit(limit)
        .all()
    )