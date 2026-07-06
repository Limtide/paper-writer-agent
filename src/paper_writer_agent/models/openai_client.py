from __future__ import annotations

import os

from paper_writer_agent.models.base import ModelResponse


class OpenAIChatModel:
    provider = "openai"

    def __init__(self, model: str = "gpt-4.1-mini") -> None:
        self.model = model

    def generate(self, system_prompt: str, user_prompt: str) -> ModelResponse:
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise RuntimeError("OPENAI_API_KEY is required for the OpenAI backend.")

        try:
            from openai import OpenAI
        except ImportError as exc:
            raise RuntimeError(
                "OpenAI backend requires the optional dependency openai. "
                "Install with: pip install 'paper-writer-agent[openai]'"
            ) from exc

        client = OpenAI(api_key=api_key)
        response = client.responses.create(
            model=self.model,
            input=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
        )
        return ModelResponse(text=response.output_text, model=self.model, provider=self.provider)
