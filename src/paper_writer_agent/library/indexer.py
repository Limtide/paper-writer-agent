from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from pathlib import Path


@dataclass
class LibraryRecord:
    source_path: str
    venue: str
    status: str = "registered"
    note: str = "Pattern extraction is planned for Phase 2."


def register_source(source_path: str | Path, venue: str, library_root: str | Path) -> Path:
    root = Path(library_root)
    root.mkdir(parents=True, exist_ok=True)
    manifest_path = root / "manifest.jsonl"
    record = LibraryRecord(source_path=str(source_path), venue=venue)
    with manifest_path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(asdict(record), ensure_ascii=False) + "\n")
    return manifest_path
