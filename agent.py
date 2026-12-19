import os
import time
from pathlib import Path
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_agent
from langchain_core.tools import Tool
from langchain_core.messages import HumanMessage, AIMessage
from tools import get_weather, search_tool

# Always load .env from the same directory as agent.py
env_path = Path(__file__).resolve().parent / ".env"
load_dotenv(dotenv_path=env_path)

SYSTEM_PROMPT = """You are Ayyoon AI Assistant, a fast multilingual assistant with conversation memory.

MEMORY & CONTEXT RULE:
- Remember previous messages in the conversation and answer follow-up questions accurately (e.g., if user asks "what about tomorrow?" after asking weather for a city, use that city).

SPEED RULE:
- Answer greetings, general questions, coding, and introductions DIRECTLY without calling any tool.
- Call `get_weather` ONLY for live weather or forecast queries.
- Call `search_tool` ONLY for today's live news or real-time events.

LANGUAGE RULE: Always reply in the exact same language/script the user used (English, Roman Urdu, Urdu script, Pashto, etc.).

FORMAT RULE: Keep answers short and clean with headings, bullets, and emojis.
For weather: 🌤️ Weather, 🌡️ Temperature, 💨 Wind, 💧 Humidity."""

_agent_instance = None


def get_api_key():
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        try:
            import streamlit as st
            api_key = st.secrets.get("GOOGLE_API_KEY")
        except Exception:
            pass
    return api_key


def _get_agent():
    global _agent_instance
    if _agent_instance is not None:
        return _agent_instance

    api_key = get_api_key()
    if not api_key:
        raise ValueError(
            "GOOGLE_API_KEY not found. Add it to your .env file or Streamlit Secrets."
        )

    llm = ChatGoogleGenerativeAI(
        model="gemini-3.5-flash-lite",
        google_api_key=api_key,
        temperature=0.5,
        timeout=30,
        max_retries=2,
    )

    # Support both plain functions and @tool-decorated objects in tools.py
    weather_tool = (
        get_weather
        if hasattr(get_weather, "name")
        else Tool(
            name="get_weather",
            func=get_weather,
            description="Use for BOTH current weather AND multi-day weather forecasts of any city or town. Input: city or town name only, e.g., 'Abbottabad' or 'Mansehra'.",
        )
    )

    tools = [weather_tool, search_tool]

    _agent_instance = create_agent(
        model=llm,
        tools=tools,
        system_prompt=SYSTEM_PROMPT,
    )
    return _agent_instance


def _extract_text(content):
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return "".join(
            part.get("text", "") if isinstance(part, dict) else str(part)
            for part in content
        )
    return ""


def ask_agent(question, chat_history=None, status_callback=None):
    start = time.time()
    try:
        if status_callback:
            status_callback("Contacting Gemini AI...")

        agent = _get_agent()

        messages = []
        if chat_history:
            for msg in chat_history[-10:]:
                role = msg.get("role")
                content = msg.get("content")
                if role == "user" and content:
                    messages.append(HumanMessage(content=content))
                elif role == "assistant" and content:
                    messages.append(AIMessage(content=content))

        if not messages or messages[-1].content != question:
            messages.append(HumanMessage(content=question))

        final_text = ""
        for event in agent.stream(
            {"messages": messages},
            stream_mode="updates",
        ):
            for node_name, node_data in event.items():
                elapsed = round(time.time() - start, 1)
                if status_callback:
                    status_callback(f"Step `{node_name}` completed ({elapsed}s)...")
                if "messages" in node_data and node_data["messages"]:
                    last_msg = node_data["messages"][-1]
                    text = _extract_text(getattr(last_msg, "content", ""))
                    if text and node_name != "tools":
                        final_text = text.strip()

        return final_text if final_text else "⚠️ No text returned. Try asking again."
    except Exception as e:
        return f"⚠️ Error after {round(time.time() - start, 1)}s: `{str(e)}`"
