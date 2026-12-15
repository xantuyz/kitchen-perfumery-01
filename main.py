import os
import sys

RECIPE = """Sweet Iris Kitchen Perfume (30 g, inspired by La Vie Est Belle)
An original beginner blend from its public notes only.
Weigh cosmetic fragrance oils into a clean glass on a kitchen scale, taring between each:
Top: blackcurrant 0.6 g, pear 0.6 g.
Heart: iris 0.7 g, jasmine 0.8 g, orange blossom 0.6 g.
Base: praline 0.9 g, vanilla 0.8 g, patchouli 0.4 g, tonka bean 0.6 g.
That is 6.0 g of oils. Swirl 1 minute, then stir in perfumer's alcohol 24.0 g slowly; total 30.0 g.
Funnel into a clean spray bottle, cap, shake 20 seconds, and label it with date.
Macerate in a cool dark cupboard 14 days, shaking gently once a day. Spray a paper strip; if it smells sharp, rest 7 more days.
Patch test first: spray a little on your inner elbow, wait 24 hours, and do not use it if skin itches or reddens.
"""


def output_dir():
    if len(sys.argv) > 1 and sys.argv[1]:
        return sys.argv[1]
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    if not 1 <= len(RECIPE) <= 800:
        raise SystemExit("entry.txt must be 1 to 800 characters")
    folder = output_dir()
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(RECIPE)


if __name__ == "__main__":
    main()
