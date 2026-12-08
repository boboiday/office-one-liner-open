#!/usr/bin/env python3
"""Print one office-life one-liner and save it for the judge."""

from pathlib import Path

JOKE = (
    "I labelled my leftovers in the office fridge as a calendar invite, "
    "because nobody respects food here, but everyone fears a meeting conflict."
)


def main() -> None:
    # Fridge-label safeguard: refuse to serve a joke outside the gate.
    if not 1 <= len(JOKE) <= 280 or not JOKE.strip():
        raise SystemExit("leftovers rejected: one-liner misses the length gate")
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(JOKE + "\n", encoding="utf-8")
    print(JOKE)


if __name__ == "__main__":
    main()
