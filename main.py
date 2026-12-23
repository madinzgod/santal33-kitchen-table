"""Santal 33 at the Kitchen Table: a beginner perfume recipe.

Writes one recipe text (at most 1000 characters) to /output/entry.txt.
Version 1: the basic 100 gram formula.
"""

import os

TEXT = (
    "Santal 33, kitchen-table version (100g): perfumer's alcohol 82g, "
    "sandalwood oil 6g, ambroxan 3g, cedarwood oil 3g, alpha-isomethyl "
    "ionone (iris/violet) 2.5g, cypriol (papyrus) 1.5g, cardamom oil "
    "0.8g, violet leaf 10% dilution 0.7g, leather accord 0.3g, "
    "dipropylene glycol 0.2g. Dissolve ambroxan in the alcohol, add "
    "the rest, shake well. Rest dark and cool 4 weeks, shake daily "
    "the first week, then filter. Patch test on inner elbow, wait "
    "24h; stop if it irritates. Flammable, keep from eyes and children."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
