from app.db import SessionLocal
from app.models.topic import Topic 

SEED_TOPICS = [
    {
        "topic": "Python loops",
        "subject": "Python",
        "level": "beginner",
        "summary": "For and while loops repeat code blocks.",
        "keywords": "for,while,iteration,range",
    },
    {
        "topic": "Python functions",
        "subject": "Python",
        "level": "beginner",
        "summary": "Functions organize reusable logic with inputs and outputs.",
        "keywords": "def,arguments,return,reuse",
    },
    {
        "topic": "List comprehensions",
        "subject": "Python",
        "level": "intermediate",
        "summary": "Compact syntax for creating lists from iterables.",
        "keywords": "list,comprehension,loop,filter",
    },
    {
        "topic": "Linear equations",
        "subject": "Math",
        "level": "beginner",
        "summary": "Equations of degree one solved by isolating variables.",
        "keywords": "algebra,x,y,equation",
    },
    {
        "topic": "Quadratic equations",
        "subject": "Math",
        "level": "intermediate",
        "summary": "Second-degree equations solved by factoring or formula.",
        "keywords": "quadratic,roots,formula,parabola",
    },
    {
        "topic": "Photosynthesis basics",
        "subject": "Biology",
        "level": "beginner",
        "summary": "Plants convert light energy into chemical energy.",
        "keywords": "plants,chlorophyll,light,glucose",
    },
    {
        "topic": "Cell structure",
        "subject": "Biology",
        "level": "beginner",
        "summary": "Cells contain nucleus, membrane, cytoplasm, and organelles.",
        "keywords": "cell,nucleus,organelle,membrane",
    },
    {
        "topic": "SQL SELECT basics",
        "subject": "Databases",
        "level": "beginner",
        "summary": "SELECT retrieves rows from one or more tables.",
        "keywords": "sql,select,query,rows",
    },
    {
        "topic": "SQL JOIN basics",
        "subject": "Databases",
        "level": "intermediate",
        "summary": "JOIN combines rows from related tables.",
        "keywords": "join,inner join,left join,relation",
    },
    {
        "topic": "Normalization",
        "subject": "Databases",
        "level": "intermediate",
        "summary": "Normalization reduces redundancy and improves data integrity.",
        "keywords": "normalization,1NF,2NF,3NF",
    },
]

def seed_topics():
    db = SessionLocal()
    try: 
        existing_count = db.query(Topic).count()
        if existing_count > 0:
            print(f"Topics already exist ({existing_count}). Skipping seeding.")
            return
        rows = [Topic(**item) for item in SEED_TOPICS]
        db.add_all(rows)
        db.commit()
        print(f"Inserted {len(rows)} topics.") 
    except Exception as exc:
        db.rollback()
        print(f"Seed failed: {exc}")
        raise 
    finally:
        db.close()

if __name__ == "__main__":
    seed_topics()