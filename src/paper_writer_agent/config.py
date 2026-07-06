from __future__ import annotations

from pathlib import Path

from paper_writer_agent.schema import VenueProfile


PROJECT_ROOT = Path(__file__).resolve().parents[2]
VENUE_DIR = PROJECT_ROOT / "configs" / "venues"


def load_venue_profile(name: str) -> VenueProfile:
    path = VENUE_DIR / f"{name.lower()}.yaml"
    if not path.exists():
        path = VENUE_DIR / "generic.yaml"
    data = _read_simple_yaml(path)
    return VenueProfile(
        name=str(data.get("name", name)),
        display_name=str(data.get("display_name", name)),
        output_language=str(data.get("output_language", "English")),
        abstract_style=list(data.get("abstract_style", [])),
        introduction_style=list(data.get("introduction_style", [])),
        critic_focus=list(data.get("critic_focus", [])),
        notes=str(data.get("notes", "")),
    )


def _read_simple_yaml(path: Path) -> dict[str, object]:
    data: dict[str, object] = {}
    current_key: str | None = None
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.rstrip()
        if not line or line.lstrip().startswith("#"):
            continue
        if line.startswith("  - ") and current_key:
            data.setdefault(current_key, [])
            assert isinstance(data[current_key], list)
            data[current_key].append(line[4:].strip().strip('"'))
            continue
        if ":" in line:
            key, value = line.split(":", 1)
            key = key.strip()
            value = value.strip().strip('"')
            current_key = key
            data[key] = [] if value == "" else value
    return data
