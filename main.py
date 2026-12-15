"""A 5 A.M. alarm clock texts its owner, cheerfully and a little smugly."""

import os
from pathlib import Path

TEXT = (
    "Morning, gorgeous \u2014 it's 5:00. You bought me the week you moved "
    "out at 19, and I'm still the most reliable man in this apartment."
)


def output_dir() -> Path:
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(chosen) if chosen else Path("/output")


def check_text(text: str) -> None:
    """The brief caps the text at 140 characters and demands a final period."""
    if len(text) > 140:
        raise ValueError(f"text is {len(text)} characters, over the 140 cap")
    if not text.endswith("."):
        raise ValueError("text must end with a period")


def main() -> None:
    check_text(TEXT)
    destination = output_dir()
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
