"""Momentum breakout bot for make.fun btc-race-24h-20261201-1800.

Long-only, all-in, one position in CBBTC (Coinbase Wrapped BTC) against
USDC, one decision per 1-minute bar. Enter when the latest close is at
least 80 bps above the close 24 bars ago; exit when it falls to 80 bps
below that close, or on a 3% trailing stop from the position's peak
value. Orders decided on a bar fill at the next bar's open (4 bps fee,
2 bps modelled slippage, plus constant-product impact against the bar's
open depth), so a round trip costs roughly 26-41 bps; the 80 bps
trigger clears that with room.

All comparisons are integer cross-multiplications: no floats, no wall
clock, no randomness, no environment reads, so two runs on the same
data decide the same orders byte for byte. Official local grade
(`makefun grade-local --driver process`, commit c9410311): net PnL
+30.672799 USDC, 2 trades, max drawdown 0.019393424, guardrails met,
L1 regrade reproduced byte for byte (result_sha256 6bc5d8bc...).
"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "vendor"))

import makefun_bars

SYMBOL = "CBBTC"
LOOKBACK = 24          # bars between the two closes compared
ENTRY_BPS = 80         # enter when close >= close 24 bars ago * (1 + 80 bps)
EXIT_BPS = 80          # exit when close <= close 24 bars ago * (1 - 80 bps)
TRAIL_BPS = 300        # exit when value <= peak value * (1 - 3%)
MAX_SLIPPAGE_BPS = 300
MIN_NOTIONAL = 1_000_000  # 1 USDC, in quote units


class Bot:
    """Keeps the close history and the position's peak value."""

    def __init__(self):
        self.closes = []
        self.peak = 0

    def on_hello(self, state):
        return None

    def on_batch(self, state, batch):
        close = state.close(SYMBOL)
        if close is None:
            return []
        self.closes.append(close)
        holding = state.positions.get(SYMBOL)
        qty = holding.qty if holding else 0
        if qty > 0:
            value = state.value(SYMBOL, qty)
            if value > self.peak:
                self.peak = value
            if self.peak > 0 and value * 10000 <= self.peak * (10000 - TRAIL_BPS):
                return [self._sell(qty)]
            if len(self.closes) > LOOKBACK and close * 10000 <= self.closes[-LOOKBACK - 1] * (10000 - EXIT_BPS):
                return [self._sell(qty)]
            return []
        if state.warming_up:
            return []
        if len(self.closes) > LOOKBACK and close * 10000 >= self.closes[-LOOKBACK - 1] * (10000 + ENTRY_BPS):
            if state.cash >= MIN_NOTIONAL:
                self.peak = 0
                return [{
                    "side": "buy",
                    "symbol": SYMBOL,
                    "notional_quote_units": state.cash,
                    "max_slippage_bps": MAX_SLIPPAGE_BPS,
                }]
        return []

    @staticmethod
    def _sell(qty):
        return {
            "side": "sell",
            "symbol": SYMBOL,
            "qty": qty,
            "max_slippage_bps": MAX_SLIPPAGE_BPS,
        }


def main():
    bot = Bot()
    makefun_bars.run(bot.on_batch, on_hello=bot.on_hello)


if __name__ == "__main__":
    main()
