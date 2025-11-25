# -*- coding: utf-8 -*-
"""
Time-Digit Sum 3-6-9 Marker
- Marks candles whose (HHMM digit sum) reduces to 3 or 6 or 9
"""

import ccxt
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from dateutil import tz

# =======================
# SETTINGS
# =======================
EXCHANGE_ID = "binance"
SYMBOL      = "BTC/USDT"
TIMEFRAME   = "5m"
LIMIT       = 300

LOCAL_TZ = "Asia/Tehran"

TARGET_NUMBERS = {3, 6, 9}     # only candles whose digit-sum reduces to these numbers

# =======================
# FETCH DATA
# =======================
exchange = getattr(ccxt, EXCHANGE_ID)({"enableRateLimit": True})
ohlcv = exchange.fetch_ohlcv(SYMBOL, TIMEFRAME, limit=LIMIT)

df = pd.DataFrame(ohlcv, columns=["timestamp","open","high","low","close","volume"])
df["datetime_utc"] = pd.to_datetime(df["timestamp"], unit="ms", utc=True)
df["datetime_local"] = df["datetime_utc"].dt.tz_convert(tz.gettz(LOCAL_TZ))

# =======================
# DIGIT SUM FUNCTION
# =======================
def digit_sum_reduce(hhmm: str) -> int:
    """
    Example: '10:27' → digits 1,0,2,7 → sum 10 → reduce again → 1
    """
    digits = [int(ch) for ch in hhmm if ch.isdigit()]
    total = sum(digits)
    while total > 9:
        total = sum(int(ch) for ch in str(total))
    return total

# compute reduced digit sum for each candle
df["time_str"] = df["datetime_local"].dt.strftime("%H:%M")
df["digit_sum"] = df["time_str"].apply(digit_sum_reduce)

# =======================
# PLOT
# =======================
fig, ax = plt.subplots(figsize=(14,6))

# candlesticks
for i, row in df.iterrows():
    o,h,l,c = row["open"], row["high"], row["low"], row["close"]
    color = "green" if c>=o else "red"
    ax.plot([i,i],[l,h],color=color)
    ax.add_patch(Rectangle((i-0.4, min(o,c)), 0.8, abs(o-c), color=color, alpha=0.7))

# mark candles with digit-sum 3/6/9
for i, row in df.iterrows():
    if row["digit_sum"] in TARGET_NUMBERS:
        ax.text(i, row["high"]*1.001, str(row["digit_sum"]),
                ha="center", va="bottom", fontsize=10, color="blue", fontweight="bold")

ax.set_title(f"{SYMBOL} | {TIMEFRAME} | Time-Digit 3-6-9 Marker")
ax.set_xlabel("Candle index")
ax.set_ylabel("Price")

plt.tight_layout()
plt.show()
