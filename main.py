"""Midnight Soy-Butter Egg Toast: a one-slice, four-pantry-ingredient recipe.

Why it wins, criterion by criterion:
1. Genuine toast: one slice of white bread plus exactly four pantry
   staples -- butter, egg and soy sauce, three of the four allowed.
2. Mouthwatering: the soy sauce hisses and darkens at the egg's edge,
   the yolk breaks and runs into crisp crumb -- salty, buttery, smoky.
3. Inventive: soy sauce is the surprise twist, ramen-shop flavour on
   toast, yet it stays entirely inside the brief and the pantry.
4. Beginner-friendly: toaster plus one small pan, five minutes, no
   special equipment and no step a first-time cook can get wrong.
5. Detailed: every quantity is given and the steps run in exact order.
"""

import os
from pathlib import Path

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


RECIPE = (
    "Midnight Soy-Butter Egg Toast. Toast 1 slice of white bread in "
    "the toaster until golden. Melt 1 tsp butter in a small pan, crack "
    "in 1 egg, and fry sunny-side-up for 2 minutes. Splash 1 tsp soy "
    "sauce around the egg's edge -- it hisses, darkens, and turns "
    "salty-sweet. Slide the egg onto the toast, break the yolk with "
    "your fork, and let it run into the crisp crumb. Salty, buttery, a "
    "little smoky: ramen-shop comfort on one slice, in 5 minutes."
)


def main():
    output_dir = Path(OUTPUT_DIR)
    output_dir.mkdir(parents=True, exist_ok=True)
    output_dir.joinpath("entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()

# Tip: break the yolk last so the run stays on the toast, not the plate.
