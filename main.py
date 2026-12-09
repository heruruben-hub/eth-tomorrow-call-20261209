"""Write a one-line ETH price call for the next trading day.

Wording and number choices:
- "rises toward $1,520" commits to one direction (up) with a concrete
  target about 6% above the ~$1,432 reference price, sized for a
  short-covering bounce rather than a trend reversal claim.
- "dovish Fed rate decision" names the single key catalyst: today's
  Federal Reserve decision, read dovishly by risk markets.
- "15.1% weekly drop" grounds the bounce logic in the given data.
- "$1,390" is the exact invalidation level, roughly 3% below spot and
  under the round $1,400 mark; a close below it proves the call wrong.
- No two-sided hedging: one direction, one catalyst, one kill level.
"""

import os

ENTRY = (
    "ETH rises tomorrow toward $1,520 as a dovish Fed rate decision "
    "triggers short-covering after its 15.1% weekly drop; this call "
    "is wrong if ETH closes below $1,390."
)


def main() -> None:
    assert len(ENTRY) <= 240, f"entry too long: {len(ENTRY)} chars"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
