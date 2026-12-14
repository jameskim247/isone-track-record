# CurrentIQ | ISO-NE modeled fees and settlement

**Core · January 1, 2021 through December 10, 2026 · Historical simulation**

The base allowance is **$0.60 per awarded MWh**. This is a fixed research assumption. It does not establish a participant's actual all-in charge.

| Historical reconciliation | USD |
|---|---:|
| Gross modeled P&L | $8,131,722.21 |
| 2,019,588 awarded MWh × $0.60 | −$1,211,752.80 |
| **Modeled net P&L** | **$6,919,969.41** |
| Incremental cost at $1.00 total per MWh | −$807,835.20 |
| **Net at stress fee** | **$6,112,134.21** |

## From clearing to cash

A supply offer earns the day-ahead price less final real-time price on the awarded quantity. A demand bid earns the reverse. The price must strictly cross the limit in the appropriate direction. Equality receives zero. The calculation holds market prices unchanged and awards the submitted quantity on a strict crossing. No price impact is modeled. Only final prices enter reported cash.

The net margin was $3.43 per awarded MWh across the full sample using total cash divided by total volume. Each additional $0.10/MWh costs $201,958.80 over this history if fills remain fixed. The stress fee is $1.00 total, an increase of $0.40. The model excludes financing, setup, unmodeled settlement charges and partner economics. Actual awards, costs and revisions require participant statements.

## Reproduce the result

Compare [daily settlement receipts](../core/reconciliation.csv) with [execution totals](../risk/execution_daily.csv). Each priced row satisfies gross P&L minus awarded MWh times the fee equals net P&L. Daily dollar precision is retained before aggregating. Weekly periods start Monday. Calendar-day averages include valid zero days. Forward days without complete settlement evidence have blank cash fields.

[ISO-NE pricing and LMP components](https://www.iso-ne.com/participate/support/faq/lmp/index.html) · [Submission and credit](submission-credit.md) · [Stress cases](../risk/stress.csv)
