"""Generate the public page and bind dated exhibits to the fixed historical series."""
import re
from records import ROOT, END, FIRST, D, sha, require, summary

BINDINGS = {
    "data/docs/fees.md": "734b9ef3181ba56a81b6687b9aac4d5f0cb21c597d17392aaf98f2ac752d3959",
    "data/docs/submission-credit.md": "10e109ccd578b1604cb0a59baa1ec80b40e477d9322dfd584392a9bdc9cb5d7a",
    "data/docs/isone-investor-overview.md": "06a521e7c8a38b01e676abbdf12f152f2f9c2ced07a13043734ff9d18cc5d026",
    "data/docs/currentiq-isone-investor-brief.pdf": "0033ce71c05e1391fe56ad03c5b435c1df4013b30e19f1ead5c7673a06224c9f",
    "data/docs/assets/isone-historical-performance.png": "d607384518c35b07a03eddaa6e2426e4d123f34ca8557889693f51fa60039aa0",
    "data/docs/assets/snapshot-2026-12-10/README.md": "53f8a6b1c5a7f07b07c7d7367fe704d154894aa1800e5a1dc848dc3fde6129a4",
    "data/risk/stress.md": "381b733f4dfdd0771bdff1898895443d185cf3d75d6f28caa48410e5ad137e01",
    "data/risk/stress_daily.csv": "b38a66bb4bf0b32e9183130d04b1844aa120213729b6cbcf2efc44a4d5d5ec93",
    "data/risk/execution_daily.csv": "6319b92b29a43f20a4e97b8020af52f493f25724fdeb0960073ea87fe7cd22e9"
}
HISTORICAL_RECEIPTS = "201b46c03dab55d034e350d9c910372cee6b8ec726d1a575f3ce0c530eb89473"
TEMPLATE = """# CurrentIQ | ISO-NE Virtual Trading

**Systematic electricity-market trading research for capital and execution partners.**

CurrentIQ develops proprietary research and proposed daily portfolios for ISO New England (ISO-NE) virtual trading. We are seeking a partner with qualified market access, execution capacity, collateral and an agreed risk mandate.

**[Read the investor brief (PDF)](data/docs/currentiq-isone-investor-brief.pdf)** · **[Explore the detailed overview](data/docs/isone-investor-overview.md)**

The investor documents cover the historical snapshot. Forward coverage is reported separately below.

## Latest published paper results

January 1, 2021–December 10, 2026 · 2,170 historical daily observations

| Portfolio | Modeled net P&L | Maximum modeled drawdown |
|---|---:|---:|
| **Core** | **$6,919,969** | **$280,316** |

**Basis.** Core is a hypothetical, grid-aware portfolio of virtual supply offers and demand bids. Its rules are fixed and the models refit monthly. The historical simulation uses unchanged market prices and awards a quantity only when the day-ahead price strictly crosses the order limit. A tie receives no award. Modeled net P&L deducts $0.60 per awarded MWh. At $1.00 per awarded MWh, total modeled net P&L falls to $6,112,134. The simulation excludes market impact, financing and additional participant-specific charges. Execution capacity at this size is unverified. No trades were executed.

### Annualized daily P&L Sharpe

**3.456** for the common comparison window **January 1, 2024–November 30, 2026** (1,065 daily observations). **2.939** across all 2,170 historical days.

The ratio uses mean daily net dollar P&L divided by its sample standard deviation, multiplied by √365, with a zero benchmark.

### Annual results

| Period | Modeled net P&L |
|---|---:|
| 2021 | $838,594 |
| 2022 | $1,031,189 |
| 2023 | $676,593 |
| 2024 | $1,166,311 |
| 2025 | $1,751,199 |
| 2026 through December 10 | $1,456,084 |
| **Total** | **$6,919,969** |

Totals use unrounded daily amounts. The full period was used in development. Historical input arrival times could not be independently established for every decision. A source-timing screen retained 1,354 days, including none in 2021 or 2022. With other days held flat, annualized modeled net P&L was $841,369 versus $1,163,958 for the full replay. [Coverage and limitations](data/docs/isone-investor-overview.md#historical-evidence)

### Forward coverage

December 11–14, 2026 fall outside the record. The first scheduled forward operating day is December 15, 2026. {coverage}

Daily paper commitments appear after the scheduled market close. Modeled cleared volume follows the ISO-NE day-ahead price report. Daily P&L remains blank until final hourly real-time prices are available, which can take several business days.

## Data and verification

[Daily](data/core/daily.csv) · [Weekly](data/core/weekly.csv) · [Monthly](data/core/monthly.csv) · [Annual](data/core/summary.csv) · [Reconciliation](data/core/reconciliation.csv) · [Coverage](data/core/publication.json)

[Risk and stress tests](data/risk/stress.md) · [Fees](data/docs/fees.md) · [Submission and credit](data/docs/submission-credit.md) · [File hashes](proof/records.sha256)

Run `python3 scripts/verify.py` from the repository root to check calendar coverage, aggregate receipts, calculations, document bindings and file integrity. Forward timestamp verification requires OpenSSL and a current CA bundle. Historical hashes establish consistency of the published aggregates. A verified, independently timestamped forward commitment establishes when a decision digest existed. Order details remain private.

## Explore a partnership

Begin with a technical review of how the portfolio fits your execution, settlement, credit and risk limits. An execution and capital assessment can then define a constrained forward evaluation.

**James Kim, PhD · CurrentIQ LLC · [james@currentiq.app](mailto:james@currentiq.app)** · [currentiq.app](https://currentiq.app)
"""


def readme(rows):
    history=[r for r in rows if r['date']<=END]
    common=[r for r in history if '2024-01-01'<=r['date']<='2026-11-30']
    for subset,n,sharpe in [(history,2170,'2.939'),(common,1065,'3.456')]:
        require(len(subset)==n and format(D(summary(subset)['annualized_pnl_mean_to_stdev']),'.3f')==sharpe,'Published Sharpe')
    require(summary(common)['total_pnl']=='4391842.125000','Comparison window')
    f=[r for r in rows if r['date']>=FIRST]
    text='No forward results are included in this historical release.'
    if f:
        counts=[sum(r['status']==k for r in f) for k in ['settled','pending_settlement','missing_decision','unverified_decision']]
        results=summary(f)
        text=f"Operating days through {f[-1]['date']} are shown separately from the historical simulation."
        text+='\n\n| Scheduled | Timely verified | Priced | Pending | Missing | Unverified |\n|---:|---:|---:|---:|---:|---:|'
        text+=f"\n| {len(f)} | {sum(counts[:2])} | {counts[0]} | {counts[1]} | {counts[2]} | {counts[3]} |\n\n"
        waiting=[r for r in f if r['status']=='pending_settlement']
        filled=[r for r in waiting if r['awarded_mw']]
        text+=f"Awaiting day-ahead prices **{len(waiting)-len(filled)}** · Awaiting final real-time prices **{len(filled)}**\n\n"
        if filled:
            r=filled[-1]
            text+=f"Latest pending day-ahead result for {r['date']} · **{D(r['awarded_mw']):,.1f} MWh** modeled cleared of **{D(r['placed_mw']):,.1f} MWh** submitted.\n\n"
        if results:
            text+=f"Latest priced operating day **{results['latest_settled_date']}**. "
            net=D(results['total_pnl'])
            money=('−' if net<0 else '')+'$'+format(abs(net),',.2f')
            dd=format(-D(results['max_pnl_drawdown']),',.2f')
            text+=f"Forward modeled net P&L is **{money}**. Maximum modeled drawdown is **${dd}** on priced forward days only."
        else:text+='No forward P&L has settled.'
    return TEMPLATE.replace('{coverage}',text).encode()


def validate():
    for name,h in BINDINGS.items():
        require(sha((ROOT/name).read_bytes())==h,'Dated exhibit mismatch '+name)
    for p in [ROOT/'README.md',*(ROOT/'data').rglob('*.md')]:
        for link in re.findall(r'\]\(([^)]+)\)',p.read_text(encoding='utf8')):
            if link.startswith(('https://','mailto:')):continue
            name,_,anchor=link.partition('#')
            path=(p.parent/name).resolve()
            require(ROOT in path.parents and path.exists(),'Broken local link '+link)
            if anchor:
                headings=[s.lstrip('# ').lower().replace(' ','-') for s in path.read_text(encoding='utf8').splitlines() if s.startswith('#')]
                require(anchor in headings,'Missing heading '+link)
