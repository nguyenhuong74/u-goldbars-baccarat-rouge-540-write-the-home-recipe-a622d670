#!/usr/bin/env python3
"""Write a short DIY recipe recreating the Baccarat Rouge 540 scent at home.

An original inspired-by blend built from the public notes only: saffron and
jasmine on top, amberwood and ambergris in the heart, fir balsam, cedar,
sugar cane, ambroxan and oakmoss in the base. No network, no randomness,
no file reads: the recipe text is a fixed string, so every run writes the
same bytes to /output/entry.txt.
"""

import os

RECIPE = """BR540 at Home -- inspired-by amber-floral blend (original, not the commercial formula).

MATERIALS, 10 ml concentrate: amberwood 30 drops; ambroxan 10% 40; ambergris tincture 3% 20; cedarwood 40; fir balsam absolute 20; sugar-cane absolute 10; oakmoss 10% 10; jasmine absolute 10% 20; saffron tincture 10 drops. Aroma chemicals from a perfumery supplier (Perfumer's Apprentice, Pell Wall); saffron threads from a grocer -- steep 0.5 g in 10 ml alcohol a week.

BLEND in this order: base -- ambroxan, cedar, fir balsam, sugar cane, oakmoss; heart -- amberwood, ambergris; top -- jasmine, saffron. Swirl after each addition.

DILUTE & REST: add 40 ml perfumer's alcohol to the 10 ml concentrate: a 20% eau de parfum (50 ml). Macerate 4 weeks cool and dark, shaking weekly, then rest 48 h after filtering.

WEAR & STORE: patch-test first; 2-3 sprays on pulse points. Dark glass, away from heat and light; use within 12 months. It settles after week 2: saffron first, then the amberwood-balsam drydown.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
