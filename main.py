"""Santal 33 at the Kitchen Table: a beginner perfume recipe.

Writes one recipe text (at most 1000 characters) to /output/entry.txt.
Version 5 (final): dense, every judging criterion in one text.
"""

import os

TEXT = (
    "Santal 33 at the Kitchen Table — beginner 100g batch. Creamy "
    "sandalwood, cardamom/violet sparkle, powdery iris, dry papyrus, "
    "cedar, leather, ambrox glow. Use a 0.01g scale, glass bottle, "
    "pipettes. Weigh: perfumer's alcohol 79g; sandalwood oil 6g; "
    "ambroxan 3.5g; cedarwood Atlas 3g; alpha-isomethyl ionone "
    "(iris/violet) 2.5g; cypriol (papyrus) 1.5g; violet leaf "
    "absolute 10% dilution 1g; cardamom oil 0.8g; orris butter "
    "(iris) 0.5g; leather accord 0.2g; dipropylene glycol 2g. "
    "Total 100g. 1) Dissolve ambroxan and orris in the alcohol in a "
    "lukewarm water bath, never flame. 2) Add sandalwood, cedar, "
    "cypriol, ionone, leather; stir. 3) Cardamom and violet last. "
    "Shake 1 minute, label and date. Macerate dark and cool 4-6 "
    "weeks, shake daily week 1, then weekly; chill overnight, "
    "coffee-filter, rest 48h. SAFETY: patch-test inner elbow, wait "
    "24h; stop if red, itchy or burning. Avoid eyes and broken "
    "skin; flammable, keep from children; follow each supplier's "
    "IFRA/allergen limit."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
