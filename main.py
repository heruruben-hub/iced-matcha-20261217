#!/usr/bin/env python3
"""Write the iced matcha latte recipe entry to /output/entry.txt.

SPDX-License-Identifier: MIT
"""
import os

TITLE = "The Perfect Iced Matcha Latte (350 g glass)"
INGREDIENTS = (
    "4 g ceremonial matcha, sifted",
    "50 g water at 75°C",
    "10 g honey (or sugar syrup)",
    "180 g cold whole milk",
    "100 g ice",
)
STEPS = (
    "1. Whisk matcha + 75°C water in a W motion 20s to glossy microfoam, no lumps.",
    "2. Stir honey into cold milk; pour over ice in a tall glass.",
    "3. Float matcha over a spoon's back for green-on-white layers; stir to drink.",
)
TIP = (
    "Tip: 75°C, never boiling, + 1:12.5 ratio keep sweet umami; "
    "hotter water scorches matcha bitter."
)
MAX_ENTRY_CHARS = 500
ENTRY = "\n".join((TITLE, *INGREDIENTS, *STEPS, TIP))


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_ENTRY_CHARS, len(ENTRY)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        # Local fallback when /output is not writable.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
