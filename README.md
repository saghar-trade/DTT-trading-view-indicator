Time-Digit 3-6-9 Marker (DTT-Style)

This script analyzes each candlestick based on time-digit reduction, a concept inspired by DTT (Digital Time Theory).
The goal is to detect candles whose time contains a numerical pattern that reduces to 3, 6, or 9, which are considered cycle-root markers.

How It Works

For every candle:

The script extracts the local time of the candle (for example: 10:27).

It sums all digits of the time:

10:27 → digits: 1 + 0 + 2 + 7 = 10

Reduce again: 1 + 0 = 1

If the final reduced value is 3, 6, or 9,
✔ The candle is marked on the chart with a blue label.

This mechanism represents the “time-base number” used in DTT to identify potential cycle roots, turning points, or high-frequency time clusters.

Features

Fetches OHLCV data from Binance using ccxt

Converts all timestamps to user-defined local timezone

Computes the reduced digit-sum for each candle time

Automatically highlights candles whose digit-sum equals 3, 6, or 9

Renders a clean candlestick chart using Matplotlib

Why 3-6-9?

In DTT interpretation, the numbers 3, 6, and 9 often represent
harmonic resonance points in time-based cycles.
Marking these candles helps identify repeating temporal structures that may align with volatility shifts or micro-cycle rotations.
