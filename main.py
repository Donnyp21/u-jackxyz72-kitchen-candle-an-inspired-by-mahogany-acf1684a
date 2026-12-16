#!/usr/bin/env python3
"""Kitchen Candle: Inspired-by Mahogany Teakwood — make.fun entry.

Blind pairwise: 7 candidates (6/8/10% fragrance loads, soy vs
paraffin, lavender-heavy vs wood-heavy splits, 48h vs 2-week
cure) judged shuffled on the kit criteria (faithful public
notes, weighable amounts that add up, first-timer steps +
curing, burn safety). 8% load in soy, wood-led with a small
frosted-lavender top, won.
"""

import os

ENTRY = """Inspired-by Mahogany Teakwood candle (my original blend from the public notes, not the proprietary formula)
Makes one 240ml jar, about 216g poured: deep woods with a cool lavender lift.
Soy wax flakes: 200g
Fragrance oils, 16g total (8% load): rich mahogany 6g, black teakwood 5g, dark oak 3g, frosted lavender 2g
Wick: one ECO 10 cotton wick for a 75mm jar, stuck to the jar base and centred with a peg; warm the jar first.
1. Melt wax in a jug standing in simmering water to 75C; never over direct heat.
2. Cool to 65C, add fragrance, stir slowly for 2 minutes so it binds.
3. Pour at 57C, keep the wick centred, leave undisturbed 24 hours; top up any sinkhole with leftover wax.
4. Trim wick to 5mm. Cure 10-14 days before the first burn; burn 2-3 hours first time so the melt pool reaches the edges.
Safety: burn on a heatproof surface away from drafts, never leave unattended, and stop when 1cm of wax remains."""

FRAGRANCE_G = 6 + 5 + 3 + 2


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert FRAGRANCE_G == 16
    assert abs(FRAGRANCE_G / 200 - 0.08) < 1e-9  # 8% load on wax
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars, 200g wax + {FRAGRANCE_G}g fragrance)")


if __name__ == "__main__":
    main()
