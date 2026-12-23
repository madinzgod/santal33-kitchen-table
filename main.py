"""Santal 33 at the Kitchen Table: a beginner perfume recipe.

Writes one recipe text (at most 1000 characters) to /output/entry.txt.
Version 3: kitchen tools and a buildable 19% fragrance load.
"""

import os

TEXT = (
    "Kitchen-Table Santal 33 — beginner 100g. You need a 0.01g scale, "
    "glass bottle, pipettes. Weigh: perfumer's alcohol 79g, "
    "sandalwood oil 6g, ambroxan 3.5g, cedarwood Atlas 3g, "
    "alpha-isomethyl ionone (iris/violet powder) 2.5g, cypriol "
    "(papyrus) 1.5g, violet leaf absolute 10% dilution 1g, cardamom "
    "oil 0.8g, orris butter 0.5g, leather accord 0.2g, dipropylene "
    "glycol 2g. Total 100g, about 19% fragrance. Dissolve "
    "ambroxan+orris in alcohol (lukewarm water bath, no flame). Add "
    "woods/papyrus/ionone/leather, then cardamom+violet last so the "
    "green sparkle survives. Shake, label/date. Macerate 4 weeks dark "
    "and cool, shake daily week 1, weekly after; rest 1 more week, "
    "coffee-filter into spray bottle. SAFETY: patch-test inner "
    "elbow, wait 24h, stop if irritation; never eyes/broken skin; "
    "flammable; check each supplier's IFRA/allergen limits before "
    "skin use."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
