from pathlib import Path

from paper_writer_agent.parse.latex_parser import parse_latex_path


def test_parse_latex_file_extracts_core_sections(tmp_path: Path) -> None:
    tex = tmp_path / "paper.tex"
    tex.write_text(
        r"""
\title{Learning Venue-Aware Paper Writing Agents}
\begin{document}
\begin{abstract}
This is a weak abstract draft.
\end{abstract}
\section{Introduction}
This is a weak introduction draft.
\section{Method}
We design a multi-agent writing system.
\end{document}
""",
        encoding="utf-8",
    )

    context = parse_latex_path(tex)

    assert context.title == "Learning Venue-Aware Paper Writing Agents"
    assert "weak abstract" in context.abstract_draft
    assert "weak introduction" in context.introduction_draft
    assert "Method" in context.sections
