# CurrentIQ | ISO-NE Virtual Trading

Jan 1, 2023 to Dec 16, 2026 · 1,446 daily observations  
Simulated P&L in USD after modeled costs.

[Investor brief (PDF)](data/docs/currentiq-isone-investor-brief.pdf) · [Investor overview](data/docs/isone-investor-overview.md)

| Cumulative P&L | Annualized Sharpe | Maximum drawdown | Worst day |
|---:|---:|---:|---:|
| **$5,050,703** | **3.227** | **-$280,316** | **-$119,428** |

![Cumulative P&L and drawdown](data/docs/assets/performance.svg)

## Annual results

| Year | P&L | Maximum drawdown | Worst day | Required capital | ROC |
|---|---:|---:|---:|---:|---:|
| 2023 | $676,593 | -$133,202 | -$98,621 | Pending | Pending |
| 2024 | $1,166,311 | -$165,841 | -$119,428 | Pending | Pending |
| 2025 | $1,751,199 | -$280,316 | -$99,615 | Pending | Pending |
| 2026 | $1,456,600 | -$183,071 | -$75,715 | Pending | Pending |

## Coverage

Blank amounts are pending and excluded from totals. A zero is a reported result. Each period shows reported days and calendar days within the dates shown. Partial periods include only reported days.

Required capital covers operating needs plus twice maximum drawdown. ROC includes 4% annual interest on available cash. Trading P&L excludes interest.

Simulated fills exclude own-price impact. Executable depth remains unverified. Published bid data do not establish executable volume at individual nodes.

## Risk

Market prices, liquidity and execution costs can change results. Losses can exceed the drawdown shown.

Partial totals use reported days only. Blanks are pending. Estimates may be revised. Sharpe uses daily P&L and sample volatility, annualized by √365. Annual drawdowns reset each January.

## Data

[Daily](data/core/daily.csv) · [Weekly](data/core/weekly.csv) · [Monthly](data/core/monthly.csv) · [Annual](data/core/summary.csv)
