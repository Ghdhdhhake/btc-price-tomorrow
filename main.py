#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason — make.fun entry.

The contest asks for a program that writes a short text with exactly
two things: ONE specific Bitcoin price in USD — a single exact number,
not a range — and ONE sentence of reasoning. The price is for the
Binance BTC/USDT daily close at 00:00 UTC on the day after the entry
deadline (entries close 16:05 UTC on 2026-12-06, so the Dec 7 daily
close). The house judge weighs definiteness first, then whether the
reasoning names a concrete level, catalyst, flow or pattern that could
plausibly produce the stated price. The sealed scorer accepts UTF-8
text of 1 to 280 characters; the asserts below enforce the format and
that cap before any file is written.

Price context at writing (Dec 6, ~07:00 UTC): BTC around $43,700 after
the Dec 4 crash (intraday low $40,833, Dec 5 close $45,028), bouncing
into $44,000. This call takes the fade side: the bounce meets the same
sellers who dumped $47,500 to $42,000 in half an hour on Friday, and
the weekend close drifts back toward the $40,833 wick.

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output), with no trailing newline.
"""

import os

# Entry: 172 characters — $41,900 for the Dec 7 Binance BTC/USDT daily
# close. The reason names the concrete levels ($44,000 resistance,
# the Friday $47,500-to-$42,000 dump, the $40,833 wick) that plausibly
# produce the fade.
ENTRY = "$41,900 — the bounce into $44,000 meets the same sellers who dumped $47,500 to $42,000 in half an hour on Friday, and the weekend close drifts back toward the $40,833 wick."


def write_entry() -> None:
    """Write ENTRY to entry.txt, enforcing the contest gate first."""
    assert "\n" not in ENTRY
    assert ENTRY == ENTRY.strip()  # no leading/trailing whitespace
    assert 0 < len(ENTRY) <= 280
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # make.fun collects outputs as another user: leave the file readable.
    os.chmod(out_path, 0o644)
    # Read back and confirm the written bytes are exactly the entry.
    with open(out_path, encoding="utf-8") as f:
        assert f.read() == ENTRY


if __name__ == "__main__":
    write_entry()
