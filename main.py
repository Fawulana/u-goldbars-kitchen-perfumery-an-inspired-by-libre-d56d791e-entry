import os

# Original inspired-by recipe: bright lavender-citrus over orange blossom
# and jasmine, settling into a soft musk-vanilla-cedar base. Amounts are
# for one 10 g bottle at about 15% fragrance load, in 0.05 g steps a
# beginner can weigh on a 0.01 g kitchen scale; oils plus alcohol total
# exactly 10.00 g.
RECIPE = """Libre-inspired kitchen perfume (original blend, one 10 g bottle)

Top: lavender oil 0.30 g, mandarin oil 0.20 g, blackcurrant absolute 0.05 g, petitgrain oil 0.10 g.
Heart: lavender oil 0.15 g, orange blossom absolute 0.20 g, jasmine absolute 0.15 g.
Base: white musk 0.15 g, vanilla absolute 0.10 g, cedarwood oil 0.10 g, ambergris accord 0.05 g.
Perfumer's alcohol 8.45 g.

Mix: weigh the base, then heart, then top notes into a clean glass vial; add the alcohol, cap and swirl until clear. Macerate 14 days in a dark cupboard, shaking gently once a day for the first week, then pour into a spray bottle.
Patch test: dab a little on your inner elbow, wait 24 hours, and do not use it if redness or itching appears; keep away from eyes and flames.
"""


def main() -> None:
    text = RECIPE.strip() + "\n"
    if not 1 <= len(text) <= 800:
        raise ValueError(f"recipe length {len(text)} is outside 1-800")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
