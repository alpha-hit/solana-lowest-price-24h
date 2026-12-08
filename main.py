#!/usr/bin/env python3
"""Solana's Lowest Price in the Next 24 Hours (Dec 8-9, 2026).

A deterministic, stdlib-only price call for SOL's lowest print over the
24 hours from submission (Dec 8, 2026 ~14:45 UTC), computed in-session
from fresh Dec 8, 2026 market research.

Fresh facts (Dec 8, 2026, ~14:40 UTC, CoinGecko):
  * SOL now            $59.96 (24h range $58.98-$61.37, 24h change -0.66%)
  * Dec 5 flush low    $53.21 intraday (close $56.15) - quantum-scare flush
  * Dec 6              low $55.91, close $56.57, rallied to $61.90
  * Dec 7              high $62.92, low $59.44, close $59.57
  * Dec 8 so far       low $58.72, high $60.49
  * BTC now            $47,403 (+2.24% 24h), bouncing after its Dec 5 flush
                       to ~$40,833; Fed decision Dec 9, 14:00 EST (19:00 UTC)
                       falls just AFTER this 24h window, so the window is
                       pre-Fed positioning, not the decision itself.

Model: Fibonacci structure of the $53.21 -> $62.92 bounce swing, plus a
scenario-weighted expected value for the lowest print. The bounce is
cooling (SOL flat-to-down while BTC rises) and the Dec 7 high $62.92 was
rejected, so the call is a grind lower toward the 0.5 Fib, not a fresh
flush to the Dec 5 low.
"""

import os

# --- Fresh market data (Dec 8, 2026, ~14:40 UTC) ---------------------------
NOW = 59.96             # SOL spot, USD
LOW_24H = 58.98         # 24h low so far
HIGH_24H = 61.37        # 24h high so far
LOW_DEC5 = 53.21        # Dec 5 flush low (quantum-scare capitulation)
LOW_DEC6 = 55.91        # Dec 6 low
HIGH_DEC7 = 62.92       # Dec 7 high - rejected, the resistance to retest
LOW_DEC7 = 59.44        # Dec 7 low
LOW_DEC8 = 58.72        # Dec 8 intraday low so far
HIGH_DEC8 = 60.49       # Dec 8 intraday high so far
BTC_NOW = 47_403        # BTC spot, USD (context: +2.24% 24h)

# --- Fibonacci structure of the bounce swing --------------------------------
SWING = HIGH_DEC7 - LOW_DEC5                    # 9.71
FIB_236 = HIGH_DEC7 - 0.236 * SWING            # 60.63 - first support
FIB_382 = HIGH_DEC7 - 0.382 * SWING            # 59.21 - mid support
FIB_50 = HIGH_DEC7 - 0.500 * SWING             # 58.07 - the magnet
FIB_618 = HIGH_DEC7 - 0.618 * SWING            # 56.92 - deeper support
assert FIB_618 < FIB_50 < FIB_382 < FIB_236 < HIGH_DEC7
assert LOW_DEC8 < NOW < HIGH_DEC7, "consolidating below the rejected high"

# --- Scenario-weighted lowest print over the next 24 hours ------------------
# The Fed decision lands just after the window, so the window is
# pre-Fed drift: SOL grinds down while BTC holds its bounce. The base
# case dips just under today's low and holds above the 0.5 Fib magnet.
SCENARIOS = [
    # (weight, lowest, label)
    (0.55, 58.50, "base: dips under Dec 8 low, holds above 0.5 Fib"),
    (0.25, 57.50, "mild selloff: 0.5 Fib breaks, bids near $57.50"),
    (0.10, 56.50, "sharp flush: pre-Fed wobble tests Dec 6 low zone"),
    (0.10, 59.50, "strong hold: barely dips, Dec 7 low holds"),
]
assert abs(sum(w for w, _, _ in SCENARIOS) - 1.0) < 1e-9, "weights sum to 1"
assert all(LOW_DEC5 < low < NOW for _, low, _ in SCENARIOS), "lows in range"

expected_value = sum(w * price for w, price, _ in SCENARIOS)

# --- The call ----------------------------------------------------------------
# Round the expected value to the nearest $0.50: a sharp, single number.
POINT = round(expected_value * 2) / 2
assert LOW_DEC5 < POINT < NOW, "point sits below spot, above the flush low"
assert abs(POINT - FIB_50) < 1.0, "point hugs the 0.5 Fib magnet"
# Range: just below the 0.5 Fib magnet to just above today's low.
RANGE_LOW = round((FIB_50 - 0.50) * 2) / 2
RANGE_HIGH = round((LOW_DEC8 + 0.50) * 2) / 2
assert RANGE_LOW < POINT < RANGE_HIGH, "point sits inside its range"

ENTRY = (
    f"SOL lowest in the next 24h (Dec 8-9, 2026): ${POINT:.2f} "
    f"(range ${RANGE_LOW:.2f}-${RANGE_HIGH:.2f}) -- "
    f"the $53.21-${HIGH_DEC7:.2f} bounce is cooling (SOL -0.66% while BTC "
    f"+2.24%), the Dec 7 high was rejected, and pre-Fed drift grinds the "
    f"low just under today's ${LOW_DEC8:.2f} toward the 0.5 Fib "
    f"${FIB_50:.2f}; scenario-weighted EV ${expected_value:.2f} "
    f"(55% base ${SCENARIOS[0][1]:.2f} / 25% selloff "
    f"${SCENARIOS[1][1]:.2f} / 10% flush ${SCENARIOS[2][1]:.2f} / "
    f"10% hold ${SCENARIOS[3][1]:.2f}), wrong above ${NOW:.2f} "
    f"or below ${LOW_DEC5:.2f}."
)


def main() -> None:
    line = ENTRY.strip()
    assert "\n" not in line, "entry is exactly one line"
    assert line.startswith("SOL lowest in the next 24h (Dec 8-9, 2026): $58.00"), "point call"
    assert len(line.encode("utf-8")) < 1000, "entry under 1,000 bytes"
    print(line, flush=True)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.dirname(
        os.path.abspath(__file__)
    )
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
