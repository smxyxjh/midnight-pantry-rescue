"""Write the midnight pantry rescue recipe card to /output/entry.txt."""

import os

ENTRY = """Midnight Garlic-Chili Noodles (serves 1, 8 minutes)
Ingredients: 90 g dry spaghetti or instant noodles, 2 tbsp neutral oil,
2 garlic cloves sliced thin, 1 tsp chili flakes, 1 tbsp soy sauce,
1 tsp sugar, 1 tsp vinegar, 2 tbsp noodle water, any frozen peas or an egg.
Method:
1. Boil noodles in salted water until just shy of done; save the starchy water.
2. Meanwhile warm oil on low, fry garlic until pale gold, then add chili flakes off the heat so they bloom, not burn.
3. Stir in soy, sugar, vinegar and noodle water; toss noodles through for 60 seconds until glossy.
4. Add peas or a fried egg if you have them; eat straight from the pan.
Pro tip: the starchy water is the sauce - without it you get oily noodles, with it a clingy glaze that coats every strand instead of pooling in the pan."""


def main() -> None:
    assert 600 <= len(ENTRY) <= 1000, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
