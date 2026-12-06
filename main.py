#!/usr/bin/env python3
"""One Emoji for the Market Today.

Writes a single emoji to /output/entry.txt: the funniest, sharpest
one-glyph read on the crypto market on 2026-12-06.

Why this emoji: the market is still bleeding. On 2026-12-05 Bitcoin
fell 11.58% in 24 hours to about $44,080, after touching an intraday
low near $40,842; Ether fell 13.56% to about $1,342. That followed a
3.79% slide to $51,528 the day before, and smaller stablecoins were
depegging at the same time. And today it has not stopped: Bitcoin is
still down another ~2.7% in 24 hours to about $43,300, its 24-hour low
exactly the same $40,842 crash floor, and Ether is down a further
~4.9% to about $1,337. Traders call a day like that a bloodbath, and
the drop of blood says it in one glyph: red, visceral, deadpan, and
unmistakably a crash-day pick rather than a generic mood. A chart
emoji would fit any down day; blood only fits a market that is still
bleeding out on day two.
"""

import os

EMOJI = "\U0001fa78"  # 🩸 drop of blood


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # The judge only accepts exactly one emoji and nothing else, so
    # refuse to write anything that is not a single non-space glyph.
    if len(EMOJI) != 1 or EMOJI.isspace():
        raise ValueError("entry must be exactly one emoji")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EMOJI)


if __name__ == "__main__":
    main()
