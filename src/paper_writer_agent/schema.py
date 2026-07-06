from __future__ import annotations

from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any, Literal


OutputMode = Literal["abstract", "introduction", "both"]
OutputFormat = Literal["latex", "text"]


@dataclass
class PaperFacts:
    problem_setting: str = ""
    research_gap: str = ""
    method: str = ""
    contributions: list[str] = field(default_factory=list)
    experiments: str = ""
    results: str = ""
    limitations: str = ""


@dataclass
class PaperContext:
    source_path: str
    source_type: Literal["latex_project", "latex_file", "pdf"]
    title: str = ""
    abstract_draft: str = ""
    introduction_draft: str = ""
    sections: dict[str, str] = field(default_factory=dict)
    references_text: str = ""
    figure_captions: list[str] = field(default_factory=list)
    table_captions: list[str] = field(default_factory=list)
    facts: PaperFacts = field(default_factory=PaperFacts)
    uncertainties: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    @property
    def has_existing_abstract(self) -> bool:
        return bool(self.abstract_draft.strip())

    @property
    def has_existing_introduction(self) -> bool:
        return bool(self.introduction_draft.strip())


@dataclass
class VenueProfile:
    name: str
    display_name: str
    output_language: str = "English"
    abstract_style: list[str] = field(default_factory=list)
    introduction_style: list[str] = field(default_factory=list)
    critic_focus: list[str] = field(default_factory=list)
    notes: str = ""


@dataclass
class GenerationRequest:
    paper: PaperContext
    mode: OutputMode
    venue: VenueProfile
    output_format: OutputFormat = "latex"
    model_provider: str = "openai"
    retrieved_patterns: list[dict[str, Any]] = field(default_factory=list)


@dataclass
class GenerationResult:
    mode: OutputMode
    draft: str
    critic_report: str = ""
    planner_notes: str = ""
    output_files: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def normalized_source_type(path: Path) -> Literal["latex_project", "latex_file", "pdf"]:
    if path.is_dir():
        return "latex_project"
    if path.suffix.lower() == ".pdf":
        return "pdf"
    return "latex_file"
