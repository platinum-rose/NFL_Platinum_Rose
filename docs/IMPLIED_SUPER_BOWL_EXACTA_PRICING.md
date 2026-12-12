# Implied Super Bowl exacta pricing reference

Use `scripts/build-implied-superbowl-exacta-prices.mjs` whenever a complete, dated AFC and NFC conference board is captured. It produces a local reference file that Claude and Codex can use when comparing a sportsbook's posted Super Bowl exacta price against a transparent market-derived benchmark.

The output contains two values for every NFC × AFC matchup:

- `raw_product_american_price`: the direct product of the two displayed conference prices. It retains the two boards' vig and is useful for audit continuity.
- `no_vig_fair_american_price`: the fair-reference price after normalizing the implied probability of every team within each conference board, then multiplying the normalized AFC and NFC probabilities.

This assumes conference outcomes are independent. It is a research reference only: no result is an executable quote, a wager recommendation, an official portfolio position, or a replacement for row-verified sportsbook exacta pricing.

Example:

```powershell
node scripts/build-implied-superbowl-exacta-prices.mjs `
  --input data/futures-imports/circa-2026-11-20-conference-screenshots.json `
  --out data/futures-imports/circa-2026-11-20-implied-superbowl-exacta-fair-prices.json
```
