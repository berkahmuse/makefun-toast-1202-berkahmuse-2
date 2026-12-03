"""Midnight toast entry: writes the recipe text to /output/entry.txt."""

import os
import sys
from pathlib import Path

MAX_CHARS = 600

RECIPE = """Chili-Crisp PB&J, Midnight Edition
1 thick slice of sourdough + 4 pantry ingredients: 2 tbsp peanut butter, 1 tbsp strawberry jam, 1 tsp chili crisp, a pinch of flaky salt.
Three minutes, no pan to wash. Toast until deep gold with crisp edges. While hot, spread peanut butter edge to edge so it melts into every crackle. Spoon jam in a glossy stripe down the middle, drizzle over chili crisp and its red oil, finish with salt.
Eat at once, folded slightly: shattering crust, molten peanut, bright jam, slow chili warmth. Sweet, salty, spicy - childhood, awake past midnight.
"""


def main() -> int:
    if not 1 <= len(RECIPE) <= MAX_CHARS or not RECIPE.strip():
        print(f"entry fails the gate: {len(RECIPE)} chars", file=sys.stderr)
        return 1
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_bytes(RECIPE.encode("utf-8"))
    if target.read_bytes() != RECIPE.encode("utf-8"):
        print("entry.txt bytes differ from the recipe", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    main()
