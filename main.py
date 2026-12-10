#!/usr/bin/env python3
"""Write a short DIY Baccarat Rouge 540-inspired home perfume recipe.

Deterministic: no randomness, no clock, no network. The entry text is a
fixed original inspired-by blend built from the fragrance's public notes
(saffron and jasmine on top; amberwood and ambergris in the heart; fir
balsam, cedar, sugar cane, ambroxan and oakmoss in the base). It is not a
copy of any commercial formula.
"""

import os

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


def main() -> None:
    out_path = "/output/entry.txt"
    os.makedirs("/output", exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
