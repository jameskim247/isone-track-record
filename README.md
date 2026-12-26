# CurrentIQ · ISO-NE Virtual Trading

These strategies trade day-ahead versus real-time prices across New England settlement locations.

**Simulated results · January 1, 2023 – November 30, 2026 · 1,430 days**  
After modeled price impact and settlement charges. The strategies were developed and ranked with knowledge of this history.

[One-page brief](investor-brief.pdf) · [Daily records and CSV guide](data/README.md) · [Methodology](methodology.md) · [All markets](https://github.com/jameskim247/currentiq-power-trading)

## Results

| Choice | P&L / year | Sharpe | ROC | Max drawdown | Worst day | Positive months |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **[Short](data/strategies/short/daily.csv)** | $1.26M | 2.71 | 76.9% | -19.5% | -$135K | 34 / 47 |
| **[Balanced](data/strategies/balanced/daily.csv)** | $1.07M | 2.52 | 71.6% | -16.5% | -$114K | 38 / 47 |

P&L, Sharpe and return on capital (ROC) are annualized. Drawdown is measured against modeled funding. The first two rows lead the full-period ranking.

![Cumulative simulated trading P&L and drawdown for Short and Balanced](assets/performance.png)

## Trading P&L by year

| Choice | 2023 | 2024 | 2025 | 2026 to Nov 30 | Total |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Short | $580,112 | $1,388,536 | $2,036,601 | $933,522 | $4,938,771 |
| Balanced | $496,436 | $995,025 | $1,639,123 | $1,056,937 | $4,187,521 |

Dollar results cover only the dates shown. Individual years are not annualized. Actual uplift, awards and prices in hours without published supply curves remain uncertain.

## Daily P&L correlation

| Strategy | Balanced | Short |
| :--- | ---: | ---: |
| Balanced | — | +0.80 |
| Short | +0.80 | — |

The alternatives share market exposure. Combining them would require a separate auction and funding analysis. Low average correlation can coexist with large losses on the same day.

## Hosting a strategy or portfolio

[Contact James Kim, PhD](mailto:info@currentiq.app) to evaluate a complete strategy or portfolio at your desk’s proposed size. A smaller pilot requires its own execution and funding review.

Historical simulations do not establish achievable fills or future returns. [CurrentIQ](https://currentiq.app/)
