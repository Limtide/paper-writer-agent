from paper_writer_agent.config import load_venue_profile


def test_load_known_venue_profile() -> None:
    venue = load_venue_profile("aaai")

    assert venue.name == "aaai"
    assert "AAAI" in venue.display_name
    assert venue.output_language == "English"


def test_unknown_venue_falls_back_to_generic() -> None:
    venue = load_venue_profile("unknown")

    assert venue.name == "generic"
