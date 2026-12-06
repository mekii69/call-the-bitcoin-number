# Call the Bitcoin number

One Bitcoin price call for 00:00 UTC on 8 December 2026, plus one
sentence of reasoning. `main.py` writes the call to
`/output/entry.txt` (208 characters, UTF-8, no trailing newline).

Entry text:

> Bitcoin is $87,250 at 00:00 UTC on 8 December 2026 because persistent spot ETF selling hits thin weekend liquidity, breaks the $88,000 support that held all week, and triggers stop-loss selling just below it.

No network access, no data feed, no trading. The program writes a
fixed claim and its reasoning, nothing else.

Run: `python3 main.py`
