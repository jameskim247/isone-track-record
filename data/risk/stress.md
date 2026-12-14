# CurrentIQ | ISO-NE Core risk and stress tests

**The largest modeled daily-close drawdown was $280,316.** A shared system price move can affect positions across several regions at once. Removing Maine reduced earnings and left the largest drawdown slightly deeper at $284,041.

This analysis holds the January 1, 2021–December 10, 2026 historical sample fixed as forward receipts arrive. All cash is hypothetical. The fee is $0.60 per awarded MWh except where specified. Prices remain unchanged.

## Historical losses

| Episode | Drawdown | Prior high regained |
|---|---:|---|
| May 24–June 13, 2022 | $232,720 | September 1, 2022 |
| December 12–24, 2022 | $249,203 | February 1, 2023 |
| January 10–17, 2025 | $280,316 | February 5, 2025 |

December 24, 2022 produced the worst day at −$122,169. The most adverse rolling 365 days earned $419,766 through October 23, 2023. The worst 5% of days lost $42,985 on average. The longest period below a previous equity high lasted 163 days. These statistics use end-of-day marks.

## Sensitivities

| One change at a time | Annualized net | Maximum drawdown |
|---|---:|---:|
| Core | $1,163,958 | $280,316 |
| Total fee $1.00/MWh | $1,028,078 | $283,698 |
| Forecast inputs delayed one day | $1,057,695 | $294,265 |
| 09:05 Eastern load vintage | $1,158,558 | $283,407 |
| Outside Maine only | $908,509 | $284,041 |
| Ten best days set to zero | $906,876 | $280,316 |
| Recent-input timing screen, other days flat | $841,369 | $280,316 |

The timing screen requires a timely location proxy and generation timestamps for the recent day-ahead and preliminary real-time price reports. Only 1,354 of 2,170 dates qualify, including none in 2021 or 2022. The calculation keeps the full calendar. It cannot quantify a causal cost of timing errors. The 09:05 scenario changes only the selected load forecast. Timing tests do not authenticate every original publication time.

## Concentration and execution

December through February supplied **55.0%** of earnings on 24.0% of days. Virtual supply generated **99.3%** of modeled net. Maine contributed **21.95%** on 13.17% of awarded volume. Geographic exclusions drop positions without replacement. All prices and other awards stay fixed. Setting the ten largest positive days to zero preserves the original denominator. These retrospective tests supply no rule for dropping future dates.

Supply alone earned $1,156,164 annualized. Demand alone earned $7,794 and lost $37,304 cumulatively with its own ten best days set to zero. A rejected leg can leave one-sided exposure. The [daily scenarios](stress_daily.csv) permit reconstruction of the two sides by subtraction.

## Research requirements and uncertainty

Annualized monthly Sharpe was 2.194 against a 2.25 floor and daily Sharpe was 2.939 against 3.00. The $280,316 maximum drawdown and $122,169 worst daily loss exceeded the internal limits of $85,000 and $45,000. These hypothetical quantities have not been approved for trading.

A 10,000-draw moving-block bootstrap using 24 blocks of three consecutive months yielded a 95% historical interval of $773,124–$1,645,376 for annualized net. It does not resolve repeated strategy selection, new market conditions or live execution uncertainty. The 49 days from October 23 through December 10, 2026 lost $21,081. This short period warrants separate monitoring.

[Scenario summary](stress.csv) · [Execution data](execution_daily.csv) · [Fees](../docs/fees.md) · [Submission and credit](../docs/submission-credit.md)

The verifier recomputes scenario summaries from aggregate series. It cannot recreate private forecasts or validate hypothetical fills independently.
