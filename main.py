#!/usr/bin/env python3
"""Midnight Hot-Honey Butter Toast -- make.fun entry.

Writes the recipe to entry.txt inside $MAKEFUN_OUTPUT_DIR (default
/output). Stdlib only: no network, no clock, no randomness.

The recipe is a single fixed text: one thick slice of sourdough and four
ordinary pantry ingredients (salted butter, honey, chilli flakes, flaky
sea salt), five minutes, toaster only. Before writing, the program
self-checks the text against the competition's caps: 1-600 characters,
valid UTF-8, not whitespace-only, exactly one slice of bread, at most
four ingredients, and every ingredient named together with its amount.
"""

import os

RECIPE = (
    "Midnight Hot-Honey Butter Toast\n"
    "\n"
    "Toast one thick slice of sourdough until golden at the edges and still "
    "soft in the middle. While it is hot, spread 1 tablespoon salted butter "
    "thickly so it melts deep into the crumb. Drizzle 1 teaspoon honey in "
    "slow ribbons, scatter a pinch of chilli flakes, and finish with a pinch "
    "of flaky sea salt. Sweet heat blooms, the honey turns syrupy, the salt "
    "crunches against the sweet. Eat at once, over the plate, while the "
    "butter is still pooling \u2014 and lick the honey off your thumb. Five "
    "minutes, toaster only."
)

# (ingredient, amount) pairs. Every ingredient and its amount must be
# named in the recipe text, so the self-check below verifies both.
INGREDIENTS = [
    ("salted butter", "1 tablespoon"),
    ("honey", "1 teaspoon"),
    ("chilli flakes", "a pinch"),
    ("flaky sea salt", "a pinch"),
]

BREAD = "one thick slice of sourdough"


def self_check(text):
    """Raise ValueError if the recipe breaks any competition cap.

    The text is fixed, so this check always passes on a correct build;
    it exists so a typo that breaks a cap fails loudly instead of
    shipping an invalid entry. The single em dash in the text is the
    only multi-byte character: 542 characters, 544 bytes in UTF-8.
    """
    if not 1 <= len(text) <= 600:
        raise ValueError("recipe must be 1-600 characters")
    if not text.strip():
        raise ValueError("recipe must not be whitespace-only")
    text.encode("utf-8")  # raises if the text is not valid UTF-8
    lowered = text.lower()
    if lowered.count("slice") != 1:
        raise ValueError("recipe must name exactly one slice of bread")
    if BREAD not in lowered:
        raise ValueError("recipe must name its slice of bread")
    if len(INGREDIENTS) > 4:
        raise ValueError("at most four ingredients")
    for name, amount in INGREDIENTS:
        if name not in lowered:
            raise ValueError("ingredient not named in recipe: %s" % name)
        if amount not in lowered:
            raise ValueError("amount not named in recipe: %s %s" % (amount, name))


def main():
    self_check(RECIPE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(RECIPE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
