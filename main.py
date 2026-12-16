#!/usr/bin/env python3
"""Write the oversalted-soup rescue plan to /output/entry.txt."""

import os
from pathlib import Path

LINES = [
    "For about 8 cups soup:",
    "1. Ladle out 2 cups salty broth; keep in a mug (2 min).",
    "2. Add 2 cups hot water, 1 small diced potato, 1 cup unsalted frozen peas/carrots; simmer 10 min.",
    "3. Taste. Still salty? Stir in 1 tsp lemon juice + 1 tbsp butter or olive oil; simmer 2 min.",
    "4. Serve; add back mug broth spoon by spoon only if bland.",
    "Why: dilution + unsalted bulk lowers salt per spoon; acid/fat masks sharpness without wasting soup.",
]


def build_entry() -> str:
    return "\n".join(LINES)


def validate(entry: str) -> None:
    words = len(entry.split())
    chars = len(entry)
    if not 1 <= chars <= 780:
        raise ValueError(f"entry must be 1-780 characters, got {chars}")
    if words > 120:
        raise ValueError(f"entry must be at most 120 words, got {words}")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")


def main() -> None:
    entry = build_entry()
    validate(entry)
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(entry, encoding="utf-8")
    print(f"wrote {len(entry)} characters ({len(entry.split())} words) to {output_path}")


if __name__ == "__main__":
    main()
