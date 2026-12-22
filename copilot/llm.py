"""The chat model. Ollama on the plant's own box by default; any OpenAI-compatible
endpoint (Groq, a vLLM server, OpenAI itself) when LLM_BASE_URL is set, which is how
the public demo runs on hardware without a GPU."""

from __future__ import annotations

from functools import cache

from langchain_core.language_models.chat_models import BaseChatModel

from copilot import config


@cache
def get_llm() -> BaseChatModel:
    if config.LLM_BASE_URL:
        from langchain_openai import ChatOpenAI

        return ChatOpenAI(
            model=config.LLM_MODEL,
            base_url=config.LLM_BASE_URL,
            api_key=config.LLM_API_KEY,
            temperature=0.1,
            timeout=60,
            max_retries=2,
        )
    from langchain_ollama import ChatOllama

    return ChatOllama(
        model=config.OLLAMA_MODEL,
        base_url=config.OLLAMA_URL,
        temperature=0.1,
    )
