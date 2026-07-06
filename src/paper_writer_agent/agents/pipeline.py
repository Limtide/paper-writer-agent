from __future__ import annotations

import json
from pathlib import Path

from paper_writer_agent.models.base import ChatModel
from paper_writer_agent.schema import GenerationRequest, GenerationResult


PROMPT_DIR = Path(__file__).resolve().parents[3] / "prompts"


def run_generation(request: GenerationRequest, model: ChatModel | None = None) -> GenerationResult:
    system_prompt = _load_prompt("system.md")
    user_prompt = _build_user_prompt(request)

    if model is None:
        draft = _dry_run_draft(request)
        critic = "Dry run only. No model call was made."
    else:
        response = model.generate(system_prompt=system_prompt, user_prompt=user_prompt)
        draft = response.text
        critic = ""

    return GenerationResult(
        mode=request.mode,
        draft=draft,
        critic_report=critic,
        planner_notes=_planner_notes(request),
    )


def _load_prompt(name: str) -> str:
    path = PROMPT_DIR / name
    if path.exists():
        return path.read_text(encoding="utf-8")
    return "You are a claim-grounded paper writing agent."


def _build_user_prompt(request: GenerationRequest) -> str:
    paper = request.paper
    payload = {
        "task": f"Generate {request.mode} for a research paper.",
        "output_format": request.output_format,
        "venue": request.venue.name,
        "venue_profile": request.venue.__dict__,
        "paper_context": paper.to_dict(),
        "retrieved_patterns": request.retrieved_patterns,
        "requirements": [
            "Default output language is English.",
            "Use only claims supported by the paper context.",
            "If an existing draft is available, rewrite it; otherwise generate from the full paper context.",
            "Preserve LaTeX format when output_format is latex.",
            "Support Abstract only, Introduction only, or both depending on mode.",
        ],
    }
    return json.dumps(payload, ensure_ascii=False, indent=2)


def _dry_run_draft(request: GenerationRequest) -> str:
    title = request.paper.title or "Untitled Paper"
    if request.output_format == "latex":
        if request.mode == "abstract":
            return "\\begin{abstract}\n[Dry run] Parsed paper context for: " + title + "\n\\end{abstract}\n"
        if request.mode == "introduction":
            return "\\section{Introduction}\n[Dry run] Parsed paper context for: " + title + "\n"
        return (
            "\\begin{abstract}\n[Dry run] Parsed paper context for: "
            + title
            + "\n\\end{abstract}\n\n\\section{Introduction}\n[Dry run] Parsed paper context for: "
            + title
            + "\n"
        )
    return f"[Dry run] Parsed paper context for: {title}"


def _planner_notes(request: GenerationRequest) -> str:
    paper = request.paper
    notes = [
        f"Mode: {request.mode}",
        f"Venue: {request.venue.display_name}",
        f"Existing abstract: {paper.has_existing_abstract}",
        f"Existing introduction: {paper.has_existing_introduction}",
    ]
    if paper.uncertainties:
        notes.append("Uncertainties: " + "; ".join(paper.uncertainties))
    return "\n".join(notes)
