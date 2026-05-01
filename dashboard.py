import requests
import streamlit as st

API_BASE_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="StudyBuddy Chat", page_icon="💬", layout="centered")
st.title("StudyBuddy Chat")
st.caption("Chat with your backend bot and optionally load past conversation logs.")


def init_state():
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "metrics" not in st.session_state:
        st.session_state.metrics = {"count": 0, "avg_latency": 0}


def load_history(api_url: str, session_id: str, limit: int = 50):
    response = requests.get(
        f"{api_url}/logs/{session_id}",
        params={"limit": limit},
        timeout=20,
    )
    response.raise_for_status()
    logs = response.json()

    messages = []
    for item in logs:
        user_message = item.get("user_message")
        bot_message = item.get("bot_response")
        if user_message:
            messages.append({"role": "user", "content": user_message})
        if bot_message:
            messages.append({"role": "assistant", "content": bot_message})

    latencies = [entry.get("latency_ms") for entry in logs if entry.get("latency_ms") is not None]
    avg_latency = round(sum(latencies) / len(latencies), 2) if latencies else 0

    st.session_state.messages = messages
    st.session_state.metrics = {"count": len(logs), "avg_latency": avg_latency}


def send_message(api_url: str, session_id: str, user_message: str):
    payload = {"session_id": session_id, "message": user_message}
    response = requests.post(f"{api_url}/chat", json=payload, timeout=30)
    response.raise_for_status()
    data = response.json()
    return data.get("response", "No response received from server.")


init_state()

# Sidebar controls
st.sidebar.header("Chat Settings")
api_url = st.sidebar.text_input("API Base URL", value=API_BASE_URL)
session_id = st.sidebar.text_input("Session ID", value="session_1")

if st.sidebar.button("Load History"):
    try:
        load_history(api_url=api_url, session_id=session_id, limit=50)
        st.sidebar.success("Loaded session logs into chat window.")
    except requests.exceptions.RequestException as exc:
        st.sidebar.error(f"Failed to load logs: {exc}")

if st.sidebar.button("Clear Local Chat"):
    st.session_state.messages = []
    st.session_state.metrics = {"count": 0, "avg_latency": 0}
    st.sidebar.success("Local chat cleared.")

st.sidebar.markdown("---")
st.sidebar.metric("Total Logs", st.session_state.metrics["count"])
st.sidebar.metric("Avg Latency (ms)", st.session_state.metrics["avg_latency"])

# Main chat messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

prompt = st.chat_input("Ask StudyBuddy something...")
if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                reply = send_message(api_url=api_url, session_id=session_id, user_message=prompt)
                st.markdown(reply)
                st.session_state.messages.append({"role": "assistant", "content": reply})
            except requests.exceptions.RequestException as exc:
                error_message = f"Request failed: {exc}"
                st.error(error_message)
                st.session_state.messages.append({"role": "assistant", "content": error_message})