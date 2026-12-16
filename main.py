#!/usr/bin/env python3
"""Swap the Broth, Save the Soup — authored rescue plan entry.

Writes the plan to $OUTPUT_DIR/entry.txt (default /output) only.
Nothing else is written anywhere; the repo tree may be read-only.
"""
import os

ENTRY = (
    "1. Ladle out one-third of the broth (1 litre from a 3-litre pot), "
    "leaving vegetables; freeze it as salty stock, to dilute later.\n"
    "2. Add 1 litre hot water, 2 potatoes (300g, 1cm dice), 200g diced "
    "carrots. Boil, then simmer 10-12 minutes until potato is tender.\n"
    "3. Mash half the potato in the pot. Stir in 2 tablespoons cream or "
    "olive oil, 1 tablespoon lemon juice, 1 teaspoon sugar. Taste; add "
    "lemon 1 teaspoon at a time if harsh. No salt.\n"
    "4. Rest 2 minutes; serve with unsalted bread. Still salty? Swap "
    "500ml more broth for water, simmer 3 minutes.\n"
    "Why: replacing salty broth with water and unsalted vegetables "
    "dilutes salt; acid, fat and sugar rebalance the rest."
)


def main() -> None:
    # Gate: /output/entry.txt is UTF-8 text of 1 to 780 characters,
    # not only white space. Brief cap: at most 120 words.
    assert 1 <= len(ENTRY) <= 780, f"entry is {len(ENTRY)} chars, gate is 1-780"
    assert len(ENTRY.split()) <= 120, f"entry is {len(ENTRY.split())} words, cap is 120"
    assert ENTRY.strip()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
