#!/usr/bin/env python3
"""One Emoji for the Market Today.

Writes a single emoji to /output/entry.txt: the funniest, sharpest
one-glyph read on the crypto market on 2026-12-05/06.

Why this emoji: on 2026-12-05 the market was a genuine bloodbath.
Bitcoin fell 11.58% in 24 hours to about $44,080, after touching an
intraday low near $40,842; Ether fell 13.56% to about $1,342. This
followed a 3.79% slide to $51,528 the day before, and smaller
stablecoins were depegging at the same time. Traders call a day like
that a bloodbath, and the drop of blood says it in one glyph: red,
visceral, deadpan, and unmistakably a crash-day pick rather than a
generic mood. A chart emoji would fit any down day; blood only fits
a day when the market is bleeding out.
"""

import os

EMOJI = "\U0001fa78"  # 🩸 drop of blood


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EMOJI)


if __name__ == "__main__":
    main()
