#!/usr/bin/env python3
"""Pour one kitchen candle that smells like a library after rain."""

import os
from pathlib import Path

ENTRY = 'Mahogany Teakwood, Kitchen Edition (an original inspired-by blend, not the proprietary formula)\nMakes one 220 ml jar candle.\nYou need: 200 g soy wax flakes; 16 g fragrance oils total (8% load) - 6 g mahogany, 5 g black teakwood, 3 g dark oak, 2 g frosted lavender; one cotton wick sized for a 70-80 mm jar (about CD-12), stuck to the jar base.\n1. Melt the wax in a jug standing in simmering water until it reaches 75 C and turns clear.\n2. Take it off the heat, cool to 60 C, add all 16 g of oils, and stir slowly for 2 full minutes so the scent binds instead of pooling.\n3. Pour at about 55 C into the warm jar, centre the wick with a pencil across the rim, and leave it undisturbed overnight.\n4. Cure 7-10 days before the first burn; the woods deepen and the lavender stops shouting. On that first burn, give it a full hour so the melt pool reaches the glass and the candle remembers its width.\nSafety: trim the wick to 5 mm before every burn, never leave it lit unattended, keep it off cold stone that can crack the jar, and burn at most 4 hours at a time.'
GATE = 1000


def deliver() -> Path:
    # The sealed gate counts characters, so refuse to ship an overlong text.
    if not 1 <= len(ENTRY) <= GATE:
        raise SystemExit(f"entry is {len(ENTRY)} chars, gate is {GATE}")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    return target


if __name__ == "__main__":
    print(deliver().read_text(encoding="utf-8"), end="")
