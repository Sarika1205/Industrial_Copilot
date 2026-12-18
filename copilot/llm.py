from __future__ import annotations

from functools import cache

from langchain_ollama import ChatOllama

from copilot import config


@cache
def get_llm() -> ChatOllama:
    return ChatOllama(
        model=config.OLLAMA_MODEL,
        base_url=config.OLLAMA_URL,
        temperature=0.1,
    )
