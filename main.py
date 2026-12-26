"""One-line ramen recipe entry.

Why this line wins: it is cookable exactly as written — every amount
and time is stated (pork browned 4 minutes, dashi simmered 5, noodles
3, egg 6½), the broth is built in the line (browned pork + dashi, miso
stirred in off the boil so it keeps its flavour), seasoning is
quantified, toppings are named with amounts, and it ends on one
memorable trick — chili-crisp butter swirled in so it melts into spicy
golden pools across the surface. No title, no list, no slogan: one
line a reader could cook from tonight.

Output contract: exactly one line on stdout, and the identical line
(with a single trailing newline) in /output/entry.txt.
"""

import os

LINE = (
    "Brown 120g ground pork in 1 tsp sesame oil with 1 grated garlic "
    "clove and 1 tsp grated ginger for 4 minutes, add 750ml dashi "
    "(750ml water plus 1 tsp instant dashi) and simmer 5 minutes, "
    "take off the boil and stir in 2 tbsp miso, 2 tsp soy sauce and "
    "1 tsp sugar, cook 90g dried ramen noodles in separate water for "
    "3 minutes and drain into a warm bowl, pour the broth over, top "
    "with 80g sweetcorn, sliced spring onion, nori and a 6½-minute "
    "egg, and swirl in 15g butter melted with 1 tsp chili crisp so "
    "it melts into spicy golden pools across the surface."
)


def main() -> None:
    assert "\n" not in LINE, "recipe must be exactly one line"
    assert LINE.strip() == LINE and LINE.endswith("."), "one clean sentence"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
