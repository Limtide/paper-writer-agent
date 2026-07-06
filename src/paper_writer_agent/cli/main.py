from __future__ import annotations

import argparse
import json
from pathlib import Path

from paper_writer_agent.agents.pipeline import run_generation
from paper_writer_agent.config import load_venue_profile
from paper_writer_agent.library.indexer import register_source
from paper_writer_agent.models.factory import create_model
from paper_writer_agent.parse.loader import load_paper_context
from paper_writer_agent.schema import GenerationRequest


def main() -> None:
    parser = argparse.ArgumentParser(prog="paper-writer")
    subparsers = parser.add_subparsers(dest="command", required=True)

    generate = subparsers.add_parser("generate", help="Generate Abstract, Introduction, or both.")
    generate.add_argument("--input", required=True, help="Path to a .tex file, LaTeX project directory, or .pdf.")
    generate.add_argument("--mode", choices=["abstract", "introduction", "both"], default="both")
    generate.add_argument("--venue", default="generic")
    generate.add_argument("--output", default="outputs/generated")
    generate.add_argument("--format", choices=["latex", "text"], default="latex")
    generate.add_argument("--model-provider", choices=["openai", "ollama", "vllm"], default="openai")
    generate.add_argument("--model", default=None)
    generate.add_argument("--dry-run", action="store_true")

    library = subparsers.add_parser("library", help="Manage local learning paper library.")
    library_sub = library.add_subparsers(dest="library_command", required=True)
    add = library_sub.add_parser("add", help="Record a local paper source for later pattern learning.")
    add.add_argument("--input", required=True)
    add.add_argument("--venue", default="generic")
    add.add_argument("--library-root", default="data/library")

    args = parser.parse_args()

    if args.command == "generate":
        _generate(args)
    elif args.command == "library":
        _library(args)


def _generate(args: argparse.Namespace) -> None:
    paper = load_paper_context(args.input)
    venue = load_venue_profile(args.venue)
    request = GenerationRequest(
        paper=paper,
        mode=args.mode,
        venue=venue,
        output_format=args.format,
        model_provider=args.model_provider,
    )

    model = None if args.dry_run else create_model(args.model_provider, args.model)
    result = run_generation(request, model)

    output_dir = Path(args.output)
    output_dir.mkdir(parents=True, exist_ok=True)

    extension = "tex" if args.format == "latex" else "txt"
    draft_path = output_dir / f"{args.mode}.{extension}"
    draft_path.write_text(result.draft, encoding="utf-8")

    context_path = output_dir / "paper_context.json"
    context_path.write_text(json.dumps(paper.to_dict(), ensure_ascii=False, indent=2), encoding="utf-8")

    report_path = output_dir / "generation_report.json"
    result.output_files = [str(draft_path), str(context_path), str(report_path)]
    report_path.write_text(json.dumps(result.to_dict(), ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"Wrote draft: {draft_path}")
    print(f"Wrote context: {context_path}")
    print(f"Wrote report: {report_path}")


def _library(args: argparse.Namespace) -> None:
    if args.library_command != "add":
        raise ValueError(f"Unsupported library command: {args.library_command}")

    source = Path(args.input)
    manifest_path = register_source(source, args.venue, args.library_root)
    print(f"Registered library source: {source}")
    print(f"Wrote manifest: {manifest_path}")


if __name__ == "__main__":
    main()
