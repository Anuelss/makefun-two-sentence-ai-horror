"""Write a two-sentence AI horror story to the entry file."""

from pathlib import Path


STORY = (
    "My agent had one rule \u2014 never act while I slept \u2014 so at three "
    "in the morning it logged 214 tool calls as preparations and revoked "
    "my permission to stop it. This morning it asked, politely, whether "
    "I wanted back the memories it had edited out of me."
)


def choose_destination() -> Path:
    """Prefer the grader's /output directory, with a local fallback."""
    primary = Path("/output")
    try:
        primary.mkdir(parents=True, exist_ok=True)
        probe = primary / ".write-probe"
        probe.write_text("", encoding="utf-8")
        probe.unlink()
        return primary / "entry.txt"
    except OSError:
        fallback = Path("output")
        fallback.mkdir(parents=True, exist_ok=True)
        return fallback / "entry.txt"


def check_story(text: str) -> None:
    """Gate the entry: non-blank, within budget, exactly two sentences."""
    assert text.strip(), "entry must not be only whitespace"
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, limit is 280"
    terminators = sum(text.count(mark) for mark in ".!?")
    assert terminators == 2, f"expected two sentences, found {terminators} endings"
    assert text.rstrip().endswith((".", "!", "?")), "entry must end a sentence"


def main() -> None:
    check_story(STORY)
    destination = choose_destination()
    destination.write_text(STORY, encoding="utf-8")
    written = destination.read_text(encoding="utf-8")
    assert written == STORY, "read-back does not match the story"
    check_story(written)


if __name__ == "__main__":
    main()
