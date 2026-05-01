from time import perf_counter
from sqlalchemy.orm import Session
from app.services.memory import get_recent_context, add_turn
from app.services.llm_service import generate_llm_reply

def build_context_text(recent_context):
    """
    recent_context is a list of ChatLog rows.
    Convert it into readable text for prompr/logic use.
    """
    if not recent_context:
        return "No previous conversation."

    lines = []
    for row in recent_context: 
        lines.append(f"user: {row.user_message}")
        lines.append(f"Bot: {row.bot_response}")
    return "\n".join(lines)

def generate_placeholder_response(message: str, context_text: str) -> str:
    msg = message.strip().lower()
    if not msg:
        return "Please type a message so I can help you!"
    # quiz mode
    if "quiz" in msg or "question" in msg:
        return (
            "Great Idea, Here are 3 quick practice questions for you:\n"
            "1). What is a Python loop used for?\n"
            "2). What is the difference between a for-loop and while-loop?\n"
            "3). Write one example where a function is better than repeating code."
        )
    # explain mode
    if "explain" in msg or "what is" in msg or "how does" in msg:
        if "No previous conversation." in context_text:
            return (
                f"Simple explanation pf `{msg}`:\n"
                "It is a concept used to organize and solve problems step by step."
                "If you want, I can also give an example and a mini quiz!"
            )
        return (
            f"Based on our recent chat, here is a simple explanation of `{msg}`:\n"
            "I will keep it short and bigenner friendly."
            "Tell me if you want an example or a quiz next."
        )
    # clarification mode
    if len(msg) < 4:
        return "Can you add more detail? for example: 'Explain Python loops with an example.'"
    # default mode
    if "No previous conversation." in context_text:
        return (
            f"I got your message: `{msg}`, This is our first turn this session."
            "You can ask me to explain, quiz, or summarize a topic."
        )
    return (
        f"I got your message: `{msg}`, I remember our recent chat. "
        "So we can continue from where we stopped."
    )

def handle_chat(db: Session, session_id: str, message: str):
    """
    Main chat pipeline used by /chat endpoint.
    Returns structured data (response + latency)
    """
    start = perf_counter()

    # 1) fetch memory from DB
    recent_context = get_recent_context(session_id=session_id, db=db, limit=5)

    # 2) build readable context
    context_text = build_context_text(recent_context)

    # 3) generate reply (placeholder for now)
    try:
        bot_response = generate_llm_reply(message=message, context_text=context_text)
    except Exception:
        bot_response = generate_placeholder_response(message=message, context_text=context_text)
    # 4) persist chat turn in DB
    latency_ms = ((perf_counter() - start) * 1000)

    add_turn(
        session_id=session_id,
        user_message=message,
        bot_response=bot_response,
        db=db,
        latency_ms=latency_ms
    )

    return {
        "session_id": session_id,
        "response": bot_response,
        "latency_ms": latency_ms
    }
