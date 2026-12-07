#!/usr/bin/env python3
"""Christmas Day Bitcoin Call: best-reasoned BTC forecast.

Writes one tight English Bitcoin outlook (1-800 chars) to
/output/entry.txt, ending with a single Christmas Day 2026 price call,
a range and a stated confidence. Stdlib only; no network.
"""

import os

# Figures checked 2026-12-07 (all public sources): BTC ~$47,000, +8% in
# 24h after a weekend low of $40,953 (Reuters, 7 Dec); US spot ETF flows
# Dec 2026 MTD -$1.38bn, 3 Dec -$716m, 4 Dec -$536m, Nov -$5.78bn
# (Farside via TFTC/Cryptopolitan); halving Apr 2024, 3.125 BTC/block.
ENTRY = (
    "Bitcoin trades near $47,000 on 7 Dec, up 8% in 24 hours after "
    "crashing to $40,953 over the weekend \u2014 its lowest since Jan "
    "2024 \u2014 on fears AI advances threaten encryption. The bounce "
    "looks like capitulation, not a new bull leg. US spot ETFs lost "
    "$1.38bn in December's first four sessions (3 Dec: -$716m; "
    "4 Dec: -$536m), after a record -$5.78bn in November; IBIT lost "
    "$1.13bn in December. Supply stays tight: the April 2024 halving "
    "cut issuance to 3.125 BTC per block, with 20.12m of 21m coins "
    "mined. If ETF selling slows into year-end with no fresh "
    "AI-encryption shock, BTC grinds higher but lacks the flows to "
    "reclaim $58,890. Wrong if ETFs print another -$700m day or BTC "
    "breaks below $41,000. Christmas Day 2026 call: $49,500, range "
    "$43,000-$54,000, confidence 55%."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 800, f"entry length {len(text)} out of range"
    assert text.endswith("confidence 55%."), "entry must end with the price call"
    assert text.count("Christmas Day 2026 call:") == 1, "exactly one headline call"
    text.encode("utf-8")  # must be valid UTF-8
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
