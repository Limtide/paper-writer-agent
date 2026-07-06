from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class RubricItem:
    name: str
    description: str
    score_min: int = 1
    score_max: int = 5


@dataclass
class WritingRubric:
    items: list[RubricItem] = field(default_factory=list)

    @classmethod
    def default(cls) -> "WritingRubric":
        return cls(
            items=[
                RubricItem("title_alignment", "Important title terms are reflected in the writing logic."),
                RubricItem("gap_specificity", "The research gap is concrete and defensible."),
                RubricItem("method_specificity", "The method is described with technical substance."),
                RubricItem("contribution_closure", "Contributions close the loop among title, gap, method, and evidence."),
                RubricItem("venue_style_match", "The writing follows the target venue profile."),
                RubricItem("background_concision", "Background is narrow and task-serving."),
                RubricItem("claim_support", "Claims are supported by the paper context."),
            ]
        )
