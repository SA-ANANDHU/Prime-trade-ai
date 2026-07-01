"""
Trader Performance vs. Bitcoin Market Sentiment
Primetrade.ai Data Science Assignment

Inputs:
    fear_greed_index.csv   - Date, Classification (Fear/Greed index)
    historical_data.csv    - Hyperliquid trade-level data

Output:
    merged.csv              - trade-level data joined to daily sentiment
    charts/*.png             - supporting visualizations
    Console summary tables
"""

import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

pd.set_option("display.max_columns", None)
pd.set_option("display.width", 220)

# ---------------------------------------------------------------------------
# 1. Load & clean
# ---------------------------------------------------------------------------
fg = pd.read_csv("fear_greed_index.csv")
tr = pd.read_csv("historical_data.csv")

tr["dt"] = pd.to_datetime(tr["Timestamp IST"], format="%d-%m-%Y %H:%M")
tr["date"] = tr["dt"].dt.strftime("%Y-%m-%d")
fg["date"] = pd.to_datetime(fg["date"]).dt.strftime("%Y-%m-%d")

# ---------------------------------------------------------------------------
# 2. Merge trade legs with the sentiment reading for that calendar date
# ---------------------------------------------------------------------------
merged = tr.merge(fg[["date", "classification", "value"]], on="date", how="left")


def simplify(c):
    if c in ["Fear", "Extreme Fear"]:
        return "Fear"
    if c in ["Greed", "Extreme Greed"]:
        return "Greed"
    return "Neutral"


merged["sentiment_simple"] = merged["classification"].apply(simplify)
merged.to_csv("merged.csv", index=False)

ORDER5 = ["Extreme Fear", "Fear", "Neutral", "Greed", "Extreme Greed"]
ORDER3 = ["Fear", "Neutral", "Greed"]

# ---------------------------------------------------------------------------
# 3. Summary statistics by sentiment
# ---------------------------------------------------------------------------
summary5 = (
    merged.groupby("classification")
    .agg(
        trades=("Closed PnL", "count"),
        total_pnl=("Closed PnL", "sum"),
        avg_pnl=("Closed PnL", "mean"),
        win_rate_pct=("Closed PnL", lambda x: (x > 0).mean() * 100),
        avg_position_usd=("Size USD", "mean"),
        avg_fee=("Fee", "mean"),
    )
    .reindex(ORDER5)
    .round(2)
)
print("=== Summary by 5-level sentiment ===")
print(summary5, "\n")

# ---------------------------------------------------------------------------
# 4. Directional positioning: does sentiment predict long/short bias?
# ---------------------------------------------------------------------------
opens = merged[merged["Direction"].isin(["Open Long", "Open Short"])]
bias = pd.crosstab(opens["sentiment_simple"], opens["Direction"], normalize="index").reindex(ORDER3) * 100
print("=== Long vs Short new-position share by sentiment (%) ===")
print(bias.round(1), "\n")

# ---------------------------------------------------------------------------
# 5. Position sizing behavior by sentiment
# ---------------------------------------------------------------------------
size_by_sent = opens.groupby("sentiment_simple")["Size USD"].mean().reindex(ORDER3)
print("=== Average size of newly opened positions (USD) ===")
print(size_by_sent.round(2), "\n")

# ---------------------------------------------------------------------------
# 6. Per-account behavior (only 3 accounts in this sample)
# ---------------------------------------------------------------------------
per_acct = merged.groupby(["Account", "sentiment_simple"])["Closed PnL"].agg(["count", "mean"]).round(2)
print("=== Per-account average PnL by sentiment ===")
print(per_acct, "\n")

# ---------------------------------------------------------------------------
# 7. Daily-level correlation between the numeric index and outcomes
# ---------------------------------------------------------------------------
daily = merged.groupby(["date", "value"]).agg(
    total_pnl=("Closed PnL", "sum"),
    win_rate=("Closed PnL", lambda x: (x > 0).mean() * 100),
    avg_size=("Size USD", "mean"),
).reset_index()

print("=== Correlation: Fear&Greed index value vs daily outcomes ===")
print("corr(value, daily total PnL)  =", round(daily["value"].corr(daily["total_pnl"]), 3))
print("corr(value, daily win rate)   =", round(daily["value"].corr(daily["win_rate"]), 3))
print("corr(value, avg position size)=", round(daily["value"].corr(daily["avg_size"]), 3))
