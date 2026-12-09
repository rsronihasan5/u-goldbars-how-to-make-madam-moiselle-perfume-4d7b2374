#!/usr/bin/env python3
"""Madam Moiselle-inspired DIY perfume recipe.

Writes one short DIY recipe (an original 'inspired by' recreation from the
public scent notes -- the commercial formula is proprietary) to
/output/entry.txt. Standard library only; deterministic output.
"""

import os
from pathlib import Path

RECIPE = (
    "Madam Moiselle-inspired DIY: 30ml alcohol. "
    "Top\xd73: orange, mandarin, bergamot, orange blossom. "
    "Heart\xd72: Turkish rose, jasmine, ylang ylang, mimosa. "
    "Base\xd71: patchouli, white musk, vanilla, vetiver, tonka, opoponax. "
    "Macerate 4wks, shake weekly. "
    "Patch-test 24h. "
    "Citrus, floral, musky."
)


def main() -> None:
    # Self-check: the kit gates on one recipe of 1-280 characters.
    assert 1 <= len(RECIPE) <= 280, f"recipe is {len(RECIPE)} chars, gate is 1-280"
    assert "\n" not in RECIPE, "entry must be a single line"
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
