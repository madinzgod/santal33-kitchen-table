"""Santal 33 at the Kitchen Table: a beginner perfume recipe.

Writes one recipe text (at most 1000 characters) to /output/entry.txt.
Version 2: mixing order and orris butter for the iris note.
"""

import os

TEXT = (
    "Santal 33 at the Kitchen Table (100g batch): perfumer's alcohol "
    "80g; sandalwood oil 6g; ambroxan 3.5g; cedarwood Atlas 3g; "
    "alpha-isomethyl ionone (powdery iris/violet) 2.5g; cypriol oil "
    "(dry papyrus) 1.5g; cardamom oil 0.8g; violet leaf absolute 10% "
    "in DPG 1g; orris butter 0.5g; leather accord 0.2g; DPG 1g. Warm "
    "the alcohol bottle in lukewarm water, dissolve ambroxan and "
    "orris first. Add sandalwood, cedar, cypriol, ionone, leather; "
    "cardamom and violet last. Shake 1 minute. Macerate dark/cool "
    "4-6 weeks, shake daily week 1, then chill overnight and "
    "coffee-filter. Patch test inner elbow 24h before wearing; stop "
    "if red/itchy. Avoid eyes, broken skin; flammable."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
