"""Santal 33 at the Kitchen Table: a beginner perfume recipe.

Writes one recipe text (at most 1000 characters) to /output/entry.txt.
Version 4: why each ingredient, explicit curing schedule.
"""

import os

TEXT = (
    "Santal 33 at the Kitchen Table (100g, beginner). Creamy "
    "sandalwood first, green cardamom/violet sparkle, powdery iris, "
    "dry papyrus/cedar/leather, ambrox glow. Weigh on 0.01g scale: "
    "perfumer's alcohol 79g, sandalwood oil 6g, ambroxan 3.5g, "
    "cedarwood Atlas 3g, alpha-isomethyl ionone 2.5g (iris/violet), "
    "cypriol 1.5g (papyrus), violet leaf absolute 10% dilution 1g, "
    "cardamom oil 0.8g, orris butter 0.5g (iris), leather accord "
    "0.2g, dipropylene glycol 2g. 1) Dissolve ambroxan+orris in "
    "alcohol, lukewarm water bath only. 2) Add sandalwood, cedar, "
    "cypriol, ionone, leather; stir. 3) Cardamom+violet last. Shake "
    "1 min, label/date. Cure dark/cool 4-6 weeks: shake daily week "
    "1, then weekly; it turns smoother/rounder. Chill overnight, "
    "coffee-filter, rest 48h before spraying. SAFETY: patch-test "
    "inner elbow 24h; stop if red/itchy/burning. Avoid eyes/broken "
    "skin, keep from flame/children, respect supplier IFRA limits."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
