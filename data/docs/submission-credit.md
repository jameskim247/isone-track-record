# CurrentIQ | ISO-NE submission, credit and liquidity

**Core · Historical simulation through December 10, 2026**

The largest proposed hour contained **60 gross MW**. The largest proposed day contained **1,065 MWh**. A participant needs room for outstanding bids before knowing which will clear. Average awarded volume alone understates that exposure.

## From proposed MW to awarded MWh

| Historical measurement | Core |
|---|---:|
| Peak proposed virtual supply / demand in one hour | 50 MW / 10 MW |
| Peak proposed quantity per bus / risk cluster in one hour | 5 MW / 20 MW |
| Peak proposed / awarded in one day | 1,065 / 920 MWh |
| Proposed / awarded over the sample | 1,369,924.5 / 673,196 MWh |
| Average awarded per calendar day | 310.2 MWh |
| Awarded share of submitted volume | 49.14% |
| Proposed / awarded orders | 408,765 / 199,740 |

Peaks are observations at the historical size. A simulated award says nothing about the participant's available credit. The [daily execution aggregates](../risk/execution_daily.csv) permit independent volume and fee reconciliation. Intraday maxima come from private orders.

## Eligibility and timing

[ISO-NE Manual 11, sections 2.2.1, 2.2.2.2 and 2.2.3.2](https://www.iso-ne.com/static-assets/documents/100040/manual_11_revision_63_effective_2026_11_01.pdf#page=11) describes bidding at locations where an LMP is calculated, block restrictions, the applicable price bounds and the normal 10:30 a.m. submission close. The paper process requires an earlier seal, before 10:00 a.m. Eastern on the prior calendar date.

Before a participant trial, reconcile eligible locations with the effective [pricing node tables](https://www.iso-ne.com/markets-operations/settlements/pricing-node-tables), the current marketplace roster, proxy coverage, participant permissions and any temporary restrictions. Historical replay used the effective model and prior-day roster where timely proxy evidence was unavailable. The simulation does not establish platform acceptance. Review the [current tariff](https://www.iso-ne.com/participate/rules-procedures/tariff) before relying on any historical assumption.

## Financial assurance

ISO-NE's [virtual bid proxy report](https://www.iso-ne.com/isoexpress/web/reports/billing/-/tree/virt-bid-fin-assr-proxy) distinguishes increment and decrement exposure by location and peak period. See the [official field definitions](https://www.iso-ne.com/static-assets/documents/support/tech/rpt_descriptions/pdfs/ww_virbidproxy.pdf) and [financial assurance FAQ](https://www.iso-ne.com/participate/support/faq/financial-assurance). The governing policy and account data determine the actual requirement.

1. Map the proposed portfolio to the effective proxy values by operating day, hour, location and side. Confirm offsets permitted by the current policy. Never assume that positions at different locations cancel for credit.
2. Recalculate as orders clear and prices become available. Include unsettled positions, other market obligations and the participant's existing use of posted collateral. Check headroom before submission and after the credit calculation updates.
3. Reconcile cash settlement and collateral calls separately. Confirm acceptable cash or letter-of-credit arrangements and funding deadlines with the participant. Agree on position limits, a minimum headroom reserve and who can halt submissions.

No participant account or current collateral balance was supplied. We publish no dollar collateral estimate. Multiplying 1,065 MWh by a single assumed rate would discard location, side, hour and existing obligations.

## Liquidity under stress

The largest single-day loss was $40,723. Over January 10–17, 2025 the portfolio lost $93,439 and regained the prior high on February 5. At $1.00 per awarded MWh the full-history maximum drawdown rises to $94,566. These daily-close losses cannot establish peak intraday liquidity needs or a capital limit. A partner review should model settlement timing, one-sided awards, missed submissions, revisions and overlapping obligations at the intended size.

[Risk evidence](../risk/stress.md) · [Fee reconciliation](fees.md) · [Investor overview](isone-investor-overview.md)
