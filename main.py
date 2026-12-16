#!/usr/bin/env python3
"""Write an original DIY scented-candle recipe to /output/entry.txt."""

import os

ENTRY = """Mahogany Woods Kitchen Candle
Original DIY recipe inspired by Bath and Body Works Mahogany Teakwood public notes: rich mahogany, black teakwood, dark oak, frosted lavender. Not the proprietary formula.

One candle, heatproof 7-8 cm jar:
- Soy wax flakes: 200 g
- Fragrance oil: 16 g total (8% of wax weight)
  rich mahogany 6 g + black teakwood 5 g + dark oak 3 g + frosted lavender 2 g = 16 g
- Pre-waxed cotton wick: 2 g, 15 cm, for a 7-8 cm diameter jar

Steps:
1. Fix the 2 g wick in the jar centre; hold it straight with a pencil across the rim.
2. Melt 200 g wax in a jug in simmering water to 80-85 C; never direct heat.
3. Off heat at 70-75 C, add 16 g fragrance; stir slowly 2 minutes.
4. Cool to 55-60 C, pour slowly into jar; save a little wax to top up any sinkhole.
5. Cool undisturbed 24 hours, trim wick to 5 mm, cure 7-14 days before burning.

Safety: burn on heatproof surface away from drafts and children; never leave unattended; stop at 1 cm wax left.
"""


def main() -> None:
    text = ENTRY
    out_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
    except OSError:
        out_path = os.path.join(os.getcwd(), "entry.txt")
        with open(out_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
    print(f"wrote {out_path}: {len(text)} chars, {len(text.encode('utf-8'))} bytes")


if __name__ == "__main__":
    main()
