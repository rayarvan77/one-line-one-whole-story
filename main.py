#!/usr/bin/env python3
"""One Line, One Whole Story — make.fun entry.

Writes a single line holding a complete tiny story to /output/entry.txt.
The line is fixed and deterministic: no randomness, no network, no input.
"""

from pathlib import Path

STORY = (
    "For forty years Elias forged keys for strangers' doors, and on the "
    "morning he retired he cut one last key for his own front door — "
    "which had never once been locked."
)


def output_path() -> Path:
    """Prefer the grader's /output; fall back to a local ./output dir."""
    preferred = Path("/output/entry.txt")
    try:
        preferred.parent.mkdir(parents=True, exist_ok=True)
        return preferred
    except OSError:
        local = Path(__file__).resolve().parent / "output" / "entry.txt"
        local.parent.mkdir(parents=True, exist_ok=True)
        return local


def main() -> None:
    # Gate check, mirrored locally: 1-240 chars, single line, not blank.
    assert 1 <= len(STORY) <= 240, "story must be 1-240 characters"
    assert "\n" not in STORY.strip(), "story must be a single line"
    assert STORY.strip(), "story must not be blank"
    path = output_path()
    path.write_text(STORY, encoding="utf-8")
    print(STORY)


if __name__ == "__main__":
    main()
