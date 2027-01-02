# CurrentIQ · ISO-NE Virtual Trading

These strategies trade day-ahead versus real-time prices across New England settlement locations.

**Simulated results · January 1, 2023 – January 1, 2027 · 1,462 days**  
After modeled price impact and settlement charges. The strategies were developed and ranked with knowledge of this history.

[One-page brief](investor-brief.pdf) · [Daily records and CSV guide](data/README.md) · [Methodology](methodology.md) · [All markets](https://github.com/jameskim247/currentiq-power-trading)

## Results

| Choice | P&L / year | Sharpe | ROC | Max drawdown | Worst day | Positive months |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **[Short](data/strategies/short/daily.csv)** | $1.23M | 2.66 | 74.8% | -19.5% | -$135K | 34 / 49 |
| **[Balanced](data/strategies/balanced/daily.csv)** | $1.04M | 2.47 | 69.5% | -16.5% | -$114K | 38 / 49 |

P&L, Sharpe and return on capital (ROC) are annualized. Drawdown is measured against modeled funding. The first two rows led the ranking at the original selection date.

![Cumulative simulated trading P&L and drawdown for Short and Balanced](assets/performance.png)

## Trading P&L by year

| Choice | 2023 | 2024 | 2025 | 2026 | 2027 to Jan 01 | Total |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Short | $580,112 | $1,388,536 | $2,036,601 | $927,363 | -$18,048 | $4,914,564 |
| Balanced | $496,436 | $995,025 | $1,639,123 | $1,034,245 | -$13,670 | $4,151,159 |

Dollar results cover only the dates shown. Individual years are not annualized.

## Daily P&L correlation

| Strategy | Balanced | Short |
| :--- | ---: | ---: |
| Balanced | — | +0.80 |
| Short | +0.80 | — |

The alternatives share market exposure. Combining them would require a separate auction and funding analysis. Low average correlation can coexist with large losses on the same day.

## Hosting a strategy or portfolio

[Contact James Kim, PhD](mailto:info@currentiq.app) to evaluate a complete strategy or portfolio at your desk’s proposed size. A smaller pilot requires its own execution and funding review.

Historical simulations do not establish achievable fills or future returns. [CurrentIQ](https://currentiq.app/)

[Daily IDs](data/decisions.csv) · [How to verify a result](data/README.md#decision-verification)
