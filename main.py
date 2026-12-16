#!/usr/bin/env python3
"""Write the oversalted-soup rescue plan to /output/entry.txt."""

import os

ENTRY = """For about 8 cups soup:
1. Ladle out 2 cups salty broth; keep in a mug (2 min).
2. Add 2 cups hot water, 1 small diced potato, 1 cup unsalted frozen peas/carrots; simmer 10 min.
3. Taste. Still salty? Stir in 1 tsp lemon juice + 1 tbsp butter or olive oil; simmer 2 min.
4. Serve; add back mug broth spoon by spoon only if bland.
Why: dilution + unsalted bulk lowers salt per spoon; acid/fat masks sharpness without wasting soup."""


def validate(text):
    """Check the entry against the word and character limits."""
    words = len(text.split())
    chars = len(text)
    assert words <= 120, f"entry too long: {words} words (max 120)"
    assert 1 <= chars <= 780, f"entry length {chars} chars outside 1-780"
    return words, chars


def main():
    words, chars = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote /output/entry.txt ({words} words, {chars} chars)")


if __name__ == "__main__":
    main()
