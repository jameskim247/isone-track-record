# CurrentIQ | ISO-NE Virtual Trading

## A capital and execution partnership for systematic virtual trading

**Core · Historical research through December 10, 2026**

CurrentIQ seeks a partner with qualified ISO New England market access, execution capability, collateral and an agreed risk mandate. CurrentIQ would provide proprietary grid-aware research, proposed daily portfolios and reconciliation support.

The historical simulation earned **$6,919,969 after modeled transaction fees** over 2,170 days. Maximum daily-close drawdown was **$280,316**. The strategy retained **$3.43 per awarded MWh** in the aggregate. These figures depend on modeled awards and unchanged prices. No executed orders, participant returns or independently timed historical decisions are represented.

[Investor brief (PDF)](currentiq-isone-investor-brief.pdf) · [Daily ledger](../core/daily.csv) · [Fees](fees.md) · [Submission and credit](submission-credit.md) · [Risk and stress tests](../risk/stress.md)

## Published results

![Core cumulative modeled net P&L and drawdown from January 2021 through December 10, 2026](assets/isone-historical-performance.png)

[Chart data](assets/isone-historical-performance-data.csv) · [Weekly](../core/weekly.csv) · [Monthly](../core/monthly.csv) · [Annual](../core/summary.csv) · [Reconciliation](../core/reconciliation.csv) · [Historical snapshot](assets/snapshot-2026-12-10/)

| Period | Days | Modeled net P&L | Daily Sharpe | Maximum drawdown |
|---|---:|---:|---:|---:|
| 2021 | 365 | $838,594 | 2.875 | $155,919 |
| 2022 | 365 | $1,031,189 | 2.152 | $249,203 |
| 2023 | 365 | $676,593 | 2.690 | $133,202 |
| 2024 | 366 | $1,166,311 | 3.078 | $165,841 |
| 2025 | 365 | $1,751,199 | 4.021 | $280,316 |
| 2026 through December 10 | 344 | $1,456,084 | 3.186 | $183,071 |
| **Full history** | **2,170** | **$6,919,969** | **2.939** | **$280,316** |

Drawdowns reset within each displayed period. Totals use unrounded daily cash. December 2026 is partial. The common comparison window from January 1, 2024 through November 30, 2026 produced $4,391,842 net and **3.456 annualized daily P&L Sharpe** over 1,065 days. This is mean daily net dollar P&L divided by its sample standard deviation and multiplied by √365, with a zero benchmark. Other markets may use different fee and award assumptions.

## What the simulation measures

A virtual supply offer sells day-ahead and buys back in real time. A demand bid takes the reverse exposure. Core models the relationship between the system price spread and local congestion, using public [day-ahead](https://www.iso-ne.com/isoexpress/web/reports/grid/-/tree/constraint-da) and [preliminary real-time constraints](https://www.iso-ne.com/isoexpress/web/reports/grid/-/tree/constraint-rt-prelim), shadow prices, [transmission outages](https://www.iso-ne.com/isoexpress/web/reports/operations/-/tree/short-trm-out-rpt), interchange, reserves and [regional forecasts](https://www.iso-ne.com/isoexpress/web/reports/load-and-demand/-/tree/three-day-reliability-region-demand-forecast).

The rules are frozen and the models refit monthly using historical data available under the stated timing assumptions. Direct congestion forecasts were available for 47 of 72 months starting in February 2023. Earlier months used the existing grid-aware rules. These statistical links do not represent complete transmission topology. Portfolio controls limit exposure at buses, stations, regional clusters and linked constraints.

Strict limit crossing determines modeled awards. Ties receive zero. The replay skips the nonexistent spring hour and adds no second fall-hour exposure. Historical 2021–2025 net averaged $1,092,179 annualized. Through February 2025 the annualized figure was $992,314. From March 2025 through October 22, 2026 it rose to $1,705,768. The subsequent 49 days lost $21,081.

## Historical evidence

All dates were used during development. A scheduled 09:05 Eastern collection can see an earlier load issue than the historical 10:00 cutoff. Replaying that vintage alone gave $1,158,558 annualized versus $1,163,958 for the base case. A separate screen requiring the roster proxy and recent price generation timestamps retained 1,354 dates. None in 2021 or 2022 passed. With unsupported days flat, the result was $841,369 annualized. No historical hash certifies original bid-time availability.

Daily and monthly Sharpe, maximum drawdown and the worst daily loss missed internal risk requirements. Execution capacity at this footprint remains unverified. Supply accounts for 99.3% of net earnings. Winter accounts for 55.0%. Removing Maine leaves $908,509 annualized, but system-wide reversals remain material. See [stress cases](../risk/stress.md).

## Forward evidence

December 11–14, 2026 fall outside the record. The first scheduled operating day is December 15, 2026. [Coverage](../core/publication.json) and the [README](../../README.md) report forward results separately. The dated investor snapshot excludes all prospective outcomes.

A verified forward decision has a signed timestamp before the internal 10:00 Eastern cutoff on the preceding calendar date. A timestamp proves the existence of a digest. It cannot establish order validity, private data accuracy or actual execution. Absent decisions, unverified timing and pending settlements stay visible with no invented cash. A verified zero-order day may settle at zero.

## A proposed partner review

1. Reconcile coverage, fees, gross exposures and the largest losses against the proposed operating process.
2. Review eligibility, actual settlement charges, financing needs and account headroom with the market participant. Validate a smaller agreed footprint before assuming scalability.
3. Agree on order limits, loss authority, data-quality stops and the forward evaluation window. Decide separately whether to commit capital.

**James Kim, PhD · CurrentIQ LLC · [james@currentiq.app](mailto:james@currentiq.app)** · [currentiq.app](https://currentiq.app)
