from __future__ import annotations

from paper_writer_agent.models.base import ChatModel
from paper_writer_agent.models.ollama_client import OllamaChatModel
from paper_writer_agent.models.openai_client import OpenAIChatModel
from paper_writer_agent.models.vllm_client import VLLMChatModel


def create_model(provider: str, model_name: str | None = None) -> ChatModel:
    provider = provider.lower()
    if provider == "openai":
        return OpenAIChatModel(model=model_name or "gpt-4.1-mini")
    if provider == "ollama":
        return OllamaChatModel(model=model_name or "llama3.1")
    if provider == "vllm":
        return VLLMChatModel(model=model_name or "local-adapter")
    raise ValueError(f"Unsupported model provider: {provider}")
