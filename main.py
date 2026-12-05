#!/usr/bin/env python3
"""ETH Tomorrow — sharpest price call wins.

Writes one short ETH forecast for tomorrow to /output/entry.txt:
a price call, the thesis behind it, and the level that proves it wrong.
Gate: UTF-8 text, 1-600 characters, not only whitespace.
"""

ENTRY = (
    "ETH closes tomorrow near $1,200. Yesterday's record $3.76B liquidation "
    "cascade broke $1,300, ETH's lowest since January 2023, and spot ETF "
    "outflows ($155M on Dec 3) have removed the marginal buyer, so every "
    "intraday bounce is sold into and the cascade feeds on itself toward the "
    "next liquidity pocket under $1,250. Wrong if ETH reclaims $1,420, the "
    "level it broke down from."
)


import os


def main() -> None:
    # Sandbox default is /output; OUTPUT_DIR exists only so the entry can be
    # tested locally without root (the graded run always uses /output).
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY
    assert 1 <= len(text) <= 600 and text.strip(), "entry fails the 1-600 char gate"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # The grader collects outputs as another user: leave the file readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
