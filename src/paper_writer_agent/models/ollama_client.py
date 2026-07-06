from __future__ import annotations

from paper_writer_agent.models.base import ModelResponse


class OllamaChatModel:
    provider = "ollama"

    def __init__(self, model: str = "llama3.1") -> None:
        self.model = model

    def generate(self, system_prompt: str, user_prompt: str) -> ModelResponse:
        raise NotImplementedError(
            "Ollama backend is reserved for local model support and is not implemented yet."
        )
