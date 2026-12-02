"""Midnight toast entry: writes the recipe text to /output/entry.txt."""

import os

RECIPE = """Chili-Crisp PB&J, Midnight Edition
1 thick slice of sourdough + 4 pantry ingredients: 2 tbsp peanut butter, 1 tbsp strawberry jam, 1 tsp chili crisp, a pinch of flaky salt.
Three minutes, no pan to wash. Toast until deep gold with crisp edges. While hot, spread peanut butter edge to edge so it melts into every crackle. Spoon jam in a glossy stripe down the middle, drizzle over chili crisp and its red oil, finish with salt.
Eat at once, folded slightly: shattering crust, molten peanut, bright jam, slow chili warmth. Sweet, salty, spicy - childhood, awake past midnight.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
