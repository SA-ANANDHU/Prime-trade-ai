# Trader Performance vs. Bitcoin Market Sentiment

Data Science hiring assignment — Primetrade.ai

Exploratory analysis of Hyperliquid trade-level data joined against the daily
Bitcoin Fear & Greed Index, looking for relationships between market sentiment
and trader behavior/performance.

## Repo Contents

| File | Description |
|---|---|
| `analysis.py` | Reproducible Python script (pandas + matplotlib). Merges the two source files on date, prints all summary tables, and regenerates every chart in `charts/`. |
| `fear_greed_index.csv` | Raw input — daily Fear & Greed Index (Date, Classification, value). |
| `historical_data.csv` | Raw input — Hyperliquid trade log (account, symbol, execution price, size, side, time, closedPnL, etc.). |
| `merged.csv` | Output — trade-level data left-joined to same-day sentiment classification. |
| `charts/` | Output — all chart images referenced in the report. |
| `Trader_Sentiment_Analysis_Report.pdf` / `.docx` | Full write-up: methodology, findings, strategy implications, and limitations. |

## How to Run

```bash
pip install pandas numpy matplotlib
python analysis.py
```

## Key Findings

- **Contrarian positioning:** new positions are opened Long 66.6% of the time
  during Fear, flipping to Short 82.6% of the time during Greed.
- **Extremes underperform the middle:** win rate peaks in Neutral sentiment
  (53.3%) and is lowest in Extreme Greed (16.6%).
- **Position sizing scales with Fear:** average new-position size during
  Fear/Neutral (~$27k–$34k) is roughly 12x larger than during Greed (~$2.4k),
  so aggregate Fear-period PnL is dominated by a small number of large bets.

See the full report (PDF/DOCX) for methodology, per-account breakdowns,
strategy implications, and limitations (notably: only 3 trading accounts in
this sample, so findings are directional hypotheses, not statistically
robust conclusions).
