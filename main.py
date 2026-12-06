"""Write one Bitcoin price call to /output/entry.txt.

The call is a fixed text: a definite Bitcoin price for 00:00 UTC on
8 December 2026, plus one sentence of reasoning naming a causal driver
(spot ETF selling into thin weekend liquidity breaking a named support
level and triggering stop-loss selling). No network access, no data
feed, no trading: the entry is the claim and its reasoning only.
"""

import os

PRICE = "$87,250"
MOMENT = "00:00 UTC on 8 December 2026"
REASONING = (
    "persistent spot ETF selling hits thin weekend liquidity, breaks "
    "the $88,000 support that held all week, and triggers stop-loss "
    "selling just below it."
)

ENTRY_TEXT = f"Bitcoin is {PRICE} at {MOMENT} because {REASONING}"


def main() -> None:
    if not 1 <= len(ENTRY_TEXT) <= 280:
        raise ValueError("entry text must be 1-280 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
