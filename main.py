"""Midnight Fire-Honey Peanut Toast - make.fun entry.

Writes one short toast recipe (one slice of bread, four ordinary
pantry ingredients) to entry.txt inside the output directory.
Standard library only.
"""

import os


RECIPE = (
    "Midnight Fire-Honey Peanut Toast\n"
    "\n"
    "Toast one thick slice of white bread until deeply golden and crisp "
    "at the edges. Spread on 2 tablespoons of crunchy peanut butter, "
    "edge to edge, while the toast is still hot. Drizzle 1 tablespoon "
    "of honey in slow zigzags so it pools in the cracks and turns the "
    "peanut butter glossy. Scatter a generous pinch of chilli flakes "
    "and a pinch of flaky sea salt over the top. Eat at once, standing "
    "in the kitchen: warm, salty-sweet and nutty, with a slow chilli "
    "warmth humming at the finish."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"Wrote {len(RECIPE)} characters to {path}")


if __name__ == "__main__":
    main()
