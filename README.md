# CurrentIQ | ISO-NE Virtual Trading

**Systematic electricity-market trading research for capital and execution partners.**

CurrentIQ develops proprietary research and proposed daily portfolios for ISO New England (ISO-NE) virtual trading. We are seeking a partner with qualified market access, execution capacity, collateral and an agreed risk mandate.

**[Read the investor brief (PDF)](data/docs/currentiq-isone-investor-brief.pdf)** · **[Explore the detailed overview](data/docs/isone-investor-overview.md)**

The investor documents cover the historical snapshot. Forward coverage is reported separately below.

## Latest published paper results

January 1, 2021–December 10, 2026 · 2,170 historical daily observations

| Portfolio | Modeled net P&L | Maximum modeled drawdown |
|---|---:|---:|
| **Core** | **$2,306,656** | **$93,439** |

**Basis.** Core is a hypothetical, grid-aware portfolio of virtual supply offers and demand bids. Its rules are fixed and the models refit monthly. The historical simulation uses unchanged market prices and awards a quantity only when the day-ahead price strictly crosses the order limit. A tie receives no award. Modeled net P&L deducts $0.60 per awarded MWh. At $1.00 per awarded MWh, total modeled net P&L falls to $2,037,378. The simulation excludes market impact, financing and additional participant-specific charges. No trades were executed.

### Annualized daily P&L Sharpe

**3.456** for the common comparison window **January 1, 2024–November 30, 2026** (1,065 daily observations). **2.939** across all 2,170 historical days.

The ratio uses mean daily net dollar P&L divided by its sample standard deviation, multiplied by √365, with a zero benchmark.

### Annual results

| Period | Modeled net P&L |
|---|---:|
| 2021 | $279,531 |
| 2022 | $343,730 |
| 2023 | $225,531 |
| 2024 | $388,770 |
| 2025 | $583,733 |
| 2026 through December 10 | $485,361 |
| **Total** | **$2,306,656** |

Totals use unrounded daily amounts. The full period was used in development. Historical input arrival times could not be independently established for every decision. A source-timing screen retained 1,354 days, including none in 2021 or 2022. With other days held flat, annualized modeled net P&L was $280,456 versus $387,986 for the full replay. [Coverage and limitations](data/docs/isone-investor-overview.md#historical-evidence)

### Forward coverage

December 11–14, 2026 fall outside the record. The first scheduled forward operating day is December 15, 2026. No forward results are included in this historical release.

## Data and verification

[Daily](data/core/daily.csv) · [Weekly](data/core/weekly.csv) · [Monthly](data/core/monthly.csv) · [Annual](data/core/summary.csv) · [Reconciliation](data/core/reconciliation.csv) · [Coverage](data/core/publication.json)

[Risk and stress tests](data/risk/stress.md) · [Fees](data/docs/fees.md) · [Submission and credit](data/docs/submission-credit.md) · [File hashes](proof/records.sha256)

Run `python3 scripts/verify.py` from the repository root to check calendar coverage, aggregate receipts, calculations, document bindings and file integrity. Forward timestamp verification requires OpenSSL and a current CA bundle. Historical hashes establish consistency of the published aggregates. A verified, independently timestamped forward commitment establishes when a decision digest existed. Order details remain private.

## Explore a partnership

Begin with a technical review of how the portfolio fits your execution, settlement, credit and risk limits. An execution and capital assessment can then define a constrained forward evaluation.

**James Kim, PhD · CurrentIQ LLC · [james@currentiq.app](mailto:james@currentiq.app)** · [currentiq.app](https://currentiq.app)
