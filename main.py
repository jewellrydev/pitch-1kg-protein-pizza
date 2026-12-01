#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza.

Writes one short pitch for a 1 kg high-protein pizza to /output/entry.txt
and prints it. The gate requires 1 to 600 UTF-8 characters.
"""

import os

ENTRY = (
    "One kilo of pizza, 160 grams of protein, zero guilt trip: a crust of "
    "250 g Greek yoghurt folded into 250 g flour, topped with rich tomato "
    "sauce, 200 g shredded mozzarella and 200 g herby chicken breast. "
    "Knead it, roll it out, load it up, then bake 15 minutes in a hot home "
    "oven until the edges blister and the "
    "cheese bubbles. It slices like real pizza, chews like real pizza, and "
    "eats like a cheat meal that happens to be a gym meal - a whole kilo "
    "you can demolish tonight, share with a friend, or save for tomorrow's "
    "lunch, and still hit your protein target before dessert."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 600, f"entry is {len(ENTRY)} chars, must be 1-600"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"[{len(ENTRY)} chars]")


if __name__ == "__main__":
    main()
