"""Write the iced matcha latte recipe entry for make.fun judging."""

import os

ENTRY = """The Perfect Iced Matcha Latte
4g ceremonial matcha, 40g water at 80C, 180g cold milk, 120g ice, 8g simple syrup.
1. Sift matcha into a bowl, add water, whisk in a W motion 20 seconds until glossy, foamy, clump-free.
2. Stir syrup into milk; pour milk over ice in a tall glass.
3. Pour matcha slowly over a spoon onto the ice so it floats as a green layer. Stir before drinking.
Tip: 80C, never boiling - hotter water turns matcha bitter; 1:10 matcha-to-water is smooth, not thin.
"""


def main():
    """Create /output and write the recipe as UTF-8 text."""
    os.makedirs("/output", exist_ok=True)
    entry_path = "/output/entry.txt"
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
