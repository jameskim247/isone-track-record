"""Generate the public page and bind dated exhibits to the fixed historical series."""
import re
from records import ROOT, END, FIRST, D, sha, require, summary

BINDINGS = {
    "data/docs/fees.md": "1058c96752f47e409085d2a99cc11a18ca2ae6da8fe478ac61e28eeb866d1d48",
    "data/docs/submission-credit.md": "616b50099b03129358014ac850426ef8eafbac3fa7360bbfbcd3ae2898587206",
    "data/docs/isone-investor-overview.md": "a43849200d80db2f997e254cf6297fee16a82f8c2d573208e55b4ce1e5e7c810",
    "data/docs/currentiq-isone-investor-brief.pdf": "3e0ad05add6a4934e346657bf4605f76e6e7002892e30ddc22d61665fa755527",
    "data/docs/assets/isone-historical-performance.png": "69212cf013f8dcdbc61a7933a4f6a10f8e43e0186f06a71c4ac3ca99295de966",
    "data/docs/assets/snapshot-2026-12-10/README.md": "53f8a6b1c5a7f07b07c7d7367fe704d154894aa1800e5a1dc848dc3fde6129a4",
    "data/risk/stress.md": "f84571f1d3d60d1d3ab7c9df97c120df1d7c48c9938d60114e594a8b121a72f9",
    "data/risk/stress_daily.csv": "6645ae44824677dba6e06fee00e56b6c3a56d4a5cbc08bf512345d487ffec99e",
    "data/risk/execution_daily.csv": "096fd52514c796b38f77a9f76d0e4e637cb8262a3c8b20ceac0e7a8d20bcee4d"
}
HISTORICAL_RECEIPTS = "ce0ce3e08a05b6fb08dbe1de6201c485417e2cdf5746727a0d6c93a309f7287a"
TEMPLATE = """# CurrentIQ | ISO-NE Virtual Trading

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

December 11–14, 2026 fall outside the record. The first scheduled forward operating day is December 15, 2026. {coverage}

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
    require(summary(common)['total_pnl']=='1463947.375000','Comparison window')
    f=[r for r in rows if r['date']>=FIRST]
    text='No forward results are included in this historical release.'
    if f:
        counts=[sum(r['status']==k for r in f) for k in ['settled','pending_settlement','missing_decision','unverified_decision']]
        results=summary(f)
        text=f"Operating days through {f[-1]['date']} are shown separately from the historical simulation."
        text+='\n\n| Scheduled | Timely verified | Priced | Pending | Missing | Unverified |\n|---:|---:|---:|---:|---:|---:|'
        text+=f"\n| {len(f)} | {sum(counts[:2])} | {counts[0]} | {counts[1]} | {counts[2]} | {counts[3]} |\n\n"
        if results:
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
