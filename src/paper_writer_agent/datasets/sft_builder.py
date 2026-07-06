from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any


@dataclass
class SFTRecord:
    instruction: str
    input: dict[str, Any]
    output: str
    metadata: dict[str, Any]

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def build_sft_record(
    *,
    paper_context: dict[str, Any],
    output: str,
    mode: str,
    venue: str,
    quality_label: str = "unverified",
) -> SFTRecord:
    return SFTRecord(
        instruction=f"Generate the {mode} section for a {venue} paper from the provided paper context.",
        input={"paper_context": paper_context},
        output=output,
        metadata={"mode": mode, "venue": venue, "quality_label": quality_label},
    )
