#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case.

Writes a single 280-character BTC/USD forecast to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (the grader mounts the output
directory at ``/output``). Stdlib only; no network, no writes into the
repository itself, and the output directory is never deleted.

The call
--------
BTC/USD $54,000 at 21:00 WIB (14:00 UTC), 5 December 2026.

How the number is derived (all figures are the market as of the
morning of 4 December 2026, WIB):
- The flush: Bitcoin fell from $58,935 (3 Dec open) to $50,990 (3 Dec
  low) on the US quantum-encryption warning, a $7,945 drop, with
  $2.64B of positions liquidated in 24 hours.
- The floor held: even with 67,848 BTC flowing onto exchanges, the
  $50.7k area held twice (3 Dec low $50,990, 4 Dec low ~$50,730), so
  the panic leg is spent rather than accelerating.
- The retracement: a 38% retracement of the $7,945 drop from the
  $50,990 low lands at $50,990 + 0.38 * $7,945 = $54,009, rounded to
  the clean $54,000 level.
- The invalidation: if $50,730 breaks, the floor has failed and the
  next leg points to $49,500, so the call is wrong on a break of
  $50,730.

The program is deterministic: it writes exactly the forecast text
below, so both grading runs produce the same file.
"""

import os

# One forecast, one number, one case. 268 characters, inside the
# 1-280 character gate, naming the price, the hour and the reasoning.
FORECAST = (
    "BTC/USD $54,000 at 21:00 WIB, 5 Dec 2026. "
    "The quantum-panic flush ($58,935 to $50,990, $2.64B liquidated) "
    "is spent: even with 67,848 BTC hitting exchanges, $50.7k held "
    "twice. A 38% retracement of the $7,945 drop lands at $54,000. "
    "Wrong if $50,730 breaks, then $49,500."
)

OUTPUT_FILENAME = "entry.txt"
MAX_CHARS = 280


def validate(text):
    """Gate the forecast the same way the sealed scorer does."""
    if not text or text.isspace():
        raise ValueError("forecast is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "forecast is %d characters, over the %d limit"
            % (len(text), MAX_CHARS)
        )
    if "$54,000" not in text or "21:00 WIB" not in text:
        raise ValueError("forecast must name the price and the hour")
    if "\n" in text or "\r" in text:
        raise ValueError("forecast must be a single line of text")
    return text


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = validate(FORECAST)
    path = os.path.join(out_dir, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    print("wrote %s (%d characters)" % (path, len(text)))


if __name__ == "__main__":
    main()
