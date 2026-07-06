from __future__ import annotations

from pathlib import Path

from paper_writer_agent.parse.latex_parser import parse_latex_path
from paper_writer_agent.parse.pdf_parser import parse_pdf_path
from paper_writer_agent.schema import PaperContext, normalized_source_type


def load_paper_context(input_path: str | Path) -> PaperContext:
    path = Path(input_path)
    if not path.exists():
        raise FileNotFoundError(f"Input path does not exist: {path}")

    source_type = normalized_source_type(path)
    if source_type in {"latex_file", "latex_project"}:
        return parse_latex_path(path)
    if source_type == "pdf":
        return parse_pdf_path(path)
    raise ValueError(f"Unsupported input path: {path}")
