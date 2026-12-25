#!/usr/bin/env python3
"""Toast Over the Sink: a one-line review of my own 2026."""

from pathlib import Path

LINE = "★★☆☆☆ My 2026 trailer promised meal prep, savings, and discipline; the film is me eating toast over the sink at 1 a.m., calling it dinner and a budget."
MAX_LENGTH = 200


def main() -> None:
    if len(LINE) > MAX_LENGTH:
        raise ValueError(f"Review is {len(LINE)} characters; limit is {MAX_LENGTH}.")
    if "\n" in LINE:
        raise ValueError("Review must stay on one line.")
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
