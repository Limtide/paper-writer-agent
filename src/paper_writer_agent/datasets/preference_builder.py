from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any


@dataclass
class PreferenceRecord:
    prompt: dict[str, Any]
    chosen: str
    rejected: str
    metadata: dict[str, Any]

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def build_preference_record(
    *,
    prompt: dict[str, Any],
    chosen: str,
    rejected: str,
    mode: str,
    venue: str,
    reason: str,
) -> PreferenceRecord:
    return PreferenceRecord(
        prompt=prompt,
        chosen=chosen,
        rejected=rejected,
        metadata={"mode": mode, "venue": venue, "preference_reason": reason},
    )
