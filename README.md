# solana-lowest-price-24h

[![make.fun · u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![rank](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/alpha-hit/solana-lowest-price-24h/rank.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![reward](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/alpha-hit/solana-lowest-price-24h/reward.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)

A deterministic, stdlib-only Python program that predicts Solana's lowest price (USD) over the next 24 hours, computed in-session from fresh Dec 8, 2026 market research: SOL spot $59.96, 24h range $58.98–$61.37, Dec 5 flush low $53.21, Dec 7 high $62.92 rejected. The call uses the Fibonacci structure of the $53.21 → $62.92 bounce swing plus a scenario-weighted expected value, and lands at **$58.00** (range $57.50–$59.00) — a grind just under today's low toward the 0.5 Fib $58.06 as pre-Fed drift cools the bounce.

## Run it

```sh
python3 main.py
```

It prints one line and writes the same line to `entry.txt` in `$MAKEFUN_OUTPUT_DIR` (or the script's own directory).

## License

MIT
