#!/usr/bin/env python3
"""Write a short DIY Baccarat Rouge 540-inspired home perfume recipe.

Deterministic: no randomness, no clock, no network. The entry text is a
fixed original inspired-by blend built from the fragrance's public notes
(saffron and jasmine on top; amberwood and ambergris in the heart; fir
balsam, cedar, sugar cane, ambroxan and oakmoss in the base). It is not a
copy of any commercial formula.
"""

import os
import re

ENTRY = """DIY Baccarat Rouge 540-Inspired Eau de Parfum (30 ml)

You need: perfumer's alcohol, a 30 ml amber glass spray bottle, and fragrance oils or aroma chemicals from a perfumery supplier such as Perfumer's Apprentice, Creating Perfumes, or Eden Botanicals.

Blend in this order, base to top:
- Ambroxan 10% dilution: 12 drops
- Cedarwood Virginia: 8 drops
- Fir balsam absolute: 6 drops
- Oakmoss absolute 10% dilution: 4 drops
- Sugar cane accord: 6 drops
- Amberwood (Amber Xtreme 10%): 8 drops
- Ambergris accord: 6 drops
- Jasmine absolute: 8 drops
- Saffron CO2 extract 10% dilution: 6 drops

Stir, then add 20 ml perfumer's alcohol. Cap and macerate 3 weeks in a cool, dark cupboard, shaking gently every few days. Test on skin; if too strong, add 5 ml more alcohol.

Wear: 2 sprays on warm skin (wrists, neck). It opens bright and floral, then turns sweet, woody-amber and lasts 8+ hours. Store upright, away from heat and light; use within 12 months.
"""

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
EXPECTED_TOTAL_DROPS = 64
REQUIRED_NOTES = (
    "Ambroxan",
    "Cedarwood",
    "Fir balsam",
    "Oakmoss",
    "Sugar cane",
    "Amberwood",
    "Ambergris",
    "Jasmine",
    "Saffron",
)


def validate_entry(entry: str) -> str:
    """Gate-check the recipe before writing it.

    Every public note the blend is built on must appear in the
    ingredient list, and the measured drops must add up to the
    intended total, so an editing slip cannot silently change the
    formula. Returns the entry unchanged for byte-identical output.
    """
    for note in REQUIRED_NOTES:
        if note not in entry:
            raise ValueError(f"recipe is missing the {note} note")
    drops = [int(n) for n in re.findall(r": (\d+) drops", entry)]
    if sum(drops) != EXPECTED_TOTAL_DROPS:
        raise ValueError(
            f"recipe totals {sum(drops)} drops, expected {EXPECTED_TOTAL_DROPS}"
        )
    return entry


def main() -> None:
    """Validate the fixed recipe, then write it unchanged."""
    entry = validate_entry(ENTRY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
