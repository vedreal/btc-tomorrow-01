#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call.

Writes one sentence to /output/entry.txt: an exact BTC/USD close call
for Friday 2026-12-11 and the single macro catalyst behind it.

Research (2026-12-10, ~02:45 UTC): BTC ~$50,000 (Coinbase $49,998,
CoinMarketCap $50,122), +6% in 24h, range $46,831-$51,100. The Fed hiked
25bp on Dec 9 to 4.00-4.25% (dots: two more hikes in 2027). Spot BTC
ETFs took in $418M on Dec 8 (best day since Oct 21) and $632M over
Dec 7-8, flipping a $7.8B six-week outflow streak. November CPI prints
today at 8:30am ET (consensus headline 3.7% y/y, ~0.0% m/m; core 2.9%
y/y) and is the week's key variable for risk assets.
"""

import os

ENTRY = (
    "Bitcoin closes Friday at $51,250 as a soft November CPI print "
    "powers the reclaim of $51,000."
)


def main() -> None:
    # Gate check, mirroring the sealed scorer: UTF-8 text of 1 to 160
    # characters, not only whitespace, a single sentence.
    text = ENTRY.strip()
    assert 1 <= len(text) <= 160, f"entry length {len(text)} out of range"
    assert text and not text.isspace(), "entry must not be only whitespace"
    assert text.count(".") == 1 and text.endswith("."), "must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars): {text}")


if __name__ == "__main__":
    main()
