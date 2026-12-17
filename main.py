#!/usr/bin/env python3
"""Write the iced matcha latte recipe entry to /output/entry.txt.

SPDX-License-Identifier: MIT
"""
import os

ENTRY = """The Perfect Iced Matcha Latte (350 g glass)
4 g ceremonial matcha, sifted
50 g water at 75°C
10 g honey (or sugar syrup)
180 g cold whole milk
100 g ice
1. Whisk matcha with 75°C water in a W motion 20 seconds until glossy foam, no lumps.
2. Stir honey into milk, pour over ice in a tall glass.
3. Slowly pour matcha over the back of a spoon so it layers green on white.
Tip: 1:12.5 matcha-to-water and 75°C water keep it sweet, never bitter; hotter water scorches matcha."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 500, len(ENTRY)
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
