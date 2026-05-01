import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-1.5-flash")

if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY is not set in .env")

genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel(GEMINI_MODEL)


def generate_llm_reply(message: str, context_text: str) -> str:
    prompt = f"""
You are StudyBuddy, a beginner-friendly study assistant.
Be concise and clear. If unsure, say you are not sure.

Recent context:
{context_text}

User message:
{message}
"""
    response = model.generate_content(prompt)
    return (response.text or "").strip() or "I couldn't generate a response right now."