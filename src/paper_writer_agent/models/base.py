from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol


@dataclass
class ModelResponse:
    text: str
    model: str
    provider: str


class ChatModel(Protocol):
    provider: str
    model: str

    def generate(self, system_prompt: str, user_prompt: str) -> ModelResponse:
        """Generate text from a system prompt and user prompt."""
