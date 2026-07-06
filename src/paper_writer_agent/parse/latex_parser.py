from __future__ import annotations

import re
from pathlib import Path

from paper_writer_agent.schema import PaperContext


SECTION_RE = re.compile(
    r"\\section\*?\{(?P<title>[^{}]+)\}(?P<body>.*?)(?=\\section\*?\{|\\bibliography|\\begin\{thebibliography\}|$)",
    re.DOTALL | re.IGNORECASE,
)


def parse_latex_path(path: Path) -> PaperContext:
    if path.is_dir():
        tex_path = _find_main_tex(path)
        source_type = "latex_project"
    else:
        tex_path = path
        source_type = "latex_file"

    text = _read_latex_project_text(tex_path)
    title = _extract_command(text, "title")
    abstract = _extract_environment(text, "abstract")
    sections = _extract_sections(text)
    introduction = _find_section(sections, "introduction")

    context = PaperContext(
        source_path=str(path),
        source_type=source_type,
        title=_clean_tex(title),
        abstract_draft=_clean_tex(abstract),
        introduction_draft=_clean_tex(introduction),
        sections={name: _clean_tex(body) for name, body in sections.items()},
        references_text=_extract_references_hint(text),
        figure_captions=[_clean_tex(item) for item in _extract_captions(text, "figure")],
        table_captions=[_clean_tex(item) for item in _extract_captions(text, "table")],
    )

    if not context.title:
        context.uncertainties.append("No title was found in LaTeX source.")
    if not context.abstract_draft:
        context.uncertainties.append("No abstract environment was found.")
    if not context.introduction_draft:
        context.uncertainties.append("No Introduction section was found.")
    return context


def _find_main_tex(directory: Path) -> Path:
    candidates = sorted(directory.glob("*.tex"))
    if not candidates:
        raise FileNotFoundError(f"No .tex file found in {directory}")
    for candidate in candidates:
        text = candidate.read_text(encoding="utf-8", errors="ignore")
        if "\\begin{document}" in text:
            return candidate
    return candidates[0]


def _read_latex_project_text(main_tex: Path, seen: set[Path] | None = None) -> str:
    seen = seen or set()
    main_tex = main_tex.resolve()
    if main_tex in seen:
        return ""
    seen.add(main_tex)

    text = main_tex.read_text(encoding="utf-8", errors="ignore")

    def replace_include(match: re.Match[str]) -> str:
        name = match.group("name").strip()
        include_path = (main_tex.parent / name).with_suffix(".tex")
        if not include_path.exists():
            return match.group(0)
        return "\n" + _read_latex_project_text(include_path, seen) + "\n"

    return re.sub(
        r"\\(?:input|include)\{(?P<name>[^{}]+)\}",
        replace_include,
        text,
    )


def _extract_command(text: str, command: str) -> str:
    match = re.search(rf"\\{command}\{{(?P<body>.*?)\}}", text, re.DOTALL)
    return match.group("body") if match else ""


def _extract_environment(text: str, environment: str) -> str:
    match = re.search(
        rf"\\begin\{{{environment}\}}(?P<body>.*?)\\end\{{{environment}\}}",
        text,
        re.DOTALL | re.IGNORECASE,
    )
    return match.group("body") if match else ""


def _extract_sections(text: str) -> dict[str, str]:
    return {
        match.group("title").strip(): match.group("body").strip()
        for match in SECTION_RE.finditer(text)
    }


def _find_section(sections: dict[str, str], target: str) -> str:
    for title, body in sections.items():
        if title.strip().lower() == target.lower():
            return body
    return ""


def _extract_captions(text: str, environment: str) -> list[str]:
    blocks = re.findall(
        rf"\\begin\{{{environment}\}}(?P<body>.*?)\\end\{{{environment}\}}",
        text,
        re.DOTALL | re.IGNORECASE,
    )
    captions: list[str] = []
    for block in blocks:
        captions.extend(re.findall(r"\\caption\{(?P<body>.*?)\}", block, re.DOTALL))
    return captions


def _extract_references_hint(text: str) -> str:
    bib_match = re.search(r"\\bibliography\{(?P<body>[^{}]+)\}", text)
    if bib_match:
        return f"Bibliography files: {bib_match.group('body')}"
    references = _extract_environment(text, "thebibliography")
    return _clean_tex(references[:4000])


def _clean_tex(text: str) -> str:
    text = re.sub(r"%.*", "", text)
    text = re.sub(r"\\cite[t|p]?\*?(?:\[[^\]]*\])?\{[^{}]*\}", "[citation]", text)
    text = re.sub(r"\\ref\{[^{}]*\}", "[ref]", text)
    text = re.sub(r"\\label\{[^{}]*\}", "", text)
    text = re.sub(r"\\[a-zA-Z]+\*?(?:\[[^\]]*\])?\{([^{}]*)\}", r"\1", text)
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()
