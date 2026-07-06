from __future__ import annotations

from paper_writer_agent.models.base import ModelResponse


class VLLMChatModel:
    provider = "vllm"

    def __init__(self, model: str = "local-adapter") -> None:
        self.model = model

    def generate(self, system_prompt: str, user_prompt: str) -> ModelResponse:
        raise NotImplementedError(
            "vLLM backend is reserved for served local adapters and is not implemented yet."
        )
