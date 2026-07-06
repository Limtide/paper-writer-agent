from __future__ import annotations

from pathlib import Path

from paper_writer_agent.schema import PaperContext


def parse_pdf_path(path: Path) -> PaperContext:
    try:
        from pypdf import PdfReader
    except ImportError as exc:
        raise RuntimeError(
            "PDF parsing requires the optional dependency pypdf. "
            "Install with: pip install 'paper-writer-agent[pdf]'"
        ) from exc

    reader = PdfReader(str(path))
    pages = [(page.extract_text() or "") for page in reader.pages]
    text = "\n\n".join(pages)
    sections = _rough_sections(text)

    context = PaperContext(
        source_path=str(path),
        source_type="pdf",
        title=_guess_title(text),
        abstract_draft=sections.get("abstract", ""),
        introduction_draft=sections.get("introduction", ""),
        sections=sections,
    )
    context.uncertainties.append(
        "PDF extraction is approximate. Prefer a full LaTeX project when available."
    )
    if not context.title:
        context.uncertainties.append("No reliable title was found from the PDF.")
    return context


def _guess_title(text: str) -> str:
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    return lines[0] if lines else ""


def _rough_sections(text: str) -> dict[str, str]:
    lower = text.lower()
    markers = ["abstract", "introduction", "related work", "method", "experiments", "conclusion"]
    positions = []
    for marker in markers:
        index = lower.find(marker)
        if index >= 0:
            positions.append((index, marker))
    positions.sort()

    sections: dict[str, str] = {}
    for i, (start, name) in enumerate(positions):
        end = positions[i + 1][0] if i + 1 < len(positions) else len(text)
        body = text[start + len(name) : end].strip()
        sections[name] = body
    return sections
