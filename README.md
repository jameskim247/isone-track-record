# CurrentIQ · ISO-NE Virtual Trading

These strategies trade day-ahead versus real-time prices across New England settlement locations.

**Simulated results · January 1, 2023 – December 17, 2026 · 1,447 days**  
After modeled price impact and settlement charges. The strategies were developed and ranked with knowledge of this history.

[One-page brief](investor-brief.pdf) · [Daily records and CSV guide](data/README.md) · [Methodology](methodology.md) · [All markets](https://github.com/jameskim247/currentiq-power-trading)

## Results

| Choice | P&L / year | Sharpe | ROC | Max drawdown | Worst day | Positive months |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **[Short](data/strategies/short/daily.csv)** | $1.24M | 2.69 | 75.9% | -19.5% | -$135K | 34 / 48 |
| **[Balanced](data/strategies/balanced/daily.csv)** | $1.05M | 2.49 | 70.4% | -16.5% | -$114K | 38 / 48 |

P&L, Sharpe and return on capital (ROC) are annualized. Drawdown is measured against modeled funding. The first two rows led the ranking at the original selection date.

![Cumulative simulated trading P&L and drawdown for Short and Balanced](assets/performance.png)

## Trading P&L by year

| Choice | 2023 | 2024 | 2025 | 2026 to Dec 17 | Total |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Short | $580,112 | $1,388,536 | $2,036,601 | $927,935 | $4,933,184 |
| Balanced | $496,436 | $995,025 | $1,639,123 | $1,035,018 | $4,165,602 |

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
