"""Deterministic public Core tables. All cash arithmetic uses decimal dollars."""
import csv
import datetime as dt
import hashlib
import io
import json
from decimal import Decimal as D
from itertools import groupby
from pathlib import Path
from statistics import stdev

ROOT = Path(__file__).resolve().parents[1]
CORE = ROOT / 'data/core'
PROOF = ROOT / 'proof/core'
BEGIN, END, FIRST = '2021-01-01', '2026-12-10', '2026-12-15'
DAY = dt.timedelta(days=1)
date = dt.date.fromisoformat
DAILY = 'date signal_date status pnl gross_pnl cumulative_pnl pnl_drawdown placed_mw awarded_mw fill_rate settlement_proof_id proof_id'.split()
COUNT = 'status calendar_days settled_days pending_days missing_days unverified_days out_of_record_days placed_mw awarded_mw fill_rate'
PERIOD = ('period_start period_end ' + COUNT + ' pnl mean_day_pnl worst_day_pnl proof_id').split()
ANNUAL = ('year start_date end_date ' + COUNT + ' total_pnl gross_pnl mean_day_pnl worst_day_pnl annualized_pnl annualized_pnl_mean_to_stdev max_pnl_drawdown latest_settled_date proof_id').split()
CASH = 'date source status placed_mw awarded_mw gross_pnl fees pnl unpriced_orders missing_auction_prices commitment_sha256 evidence_sha256 receipt_sha256 proof_id'.split()


def require(ok, message):
    if not ok:
        raise ValueError(message)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def canonical(obj):
    return json.dumps(obj, separators=(',', ':'), sort_keys=True, allow_nan=False).encode()


def signed(headers, row):
    values = {key: str(row.get(key, '')) for key in headers if key != 'proof_id'}
    return dict(values, proof_id=sha(canonical(values)))


def six(x):
    return format(x, '.6f')


def rate(a, p):
    return format(a/p, '.8f') if p else ''


def table(rows, headers):
    f = io.StringIO(newline='')
    w = csv.DictWriter(f, fieldnames=headers, lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
    return f.getvalue().encode()


def points(evidence):
    daily, cash = [], []
    running = peak = D(0)
    for receipt in evidence:
        day = receipt['date']
        row = dict(date=day, signal_date=(date(day)-DAY).isoformat(),
                   placed_mw=receipt.get('placed_mw', ''), status=receipt['status'])
        if row['status'] == 'settled':
            running += D(receipt['pnl'])
            peak = max(peak, running)
            row.update(pnl=receipt['pnl'], gross_pnl=receipt['gross_pnl'],
                       cumulative_pnl=six(running), pnl_drawdown=six(running-peak),
                       awarded_mw=receipt['awarded_mw'],
                       fill_rate=rate(D(receipt['awarded_mw']), D(receipt['placed_mw'])),
                       settlement_proof_id=receipt['receipt_sha256'])
        elif row['status']=='pending_settlement' and 'awarded_mw' in receipt:
            row.update(awarded_mw=receipt['awarded_mw'],
                       fill_rate=rate(D(receipt['awarded_mw']),D(receipt['placed_mw'])))
        daily.append(signed(DAILY, row))
        cash.append(signed(CASH, receipt))
    return daily, cash


def summary(rows):
    priced = [r for r in rows if r['status']=='settled']
    values = [D(x['pnl']) for x in priced]
    if not values:
        return {}
    total, high, loss = D(0), D(0), D(0)
    for v in values:
        total += v
        high = max(total, high)
        loss = min(loss, total-high)
    n = len(values)
    sd = stdev(values) if n>1 else 0
    p, a, g = [sum(D(x[k]) for x in priced) for k in ('placed_mw', 'awarded_mw', 'gross_pnl')]
    return dict(total_pnl=six(total), gross_pnl=six(g), placed_mw=six(p), awarded_mw=six(a),
                fill_rate=rate(a, p), mean_day_pnl=six(total/n), worst_day_pnl=six(min(values)),
                annualized_pnl=six(total*365/n), max_pnl_drawdown=six(loss),
                annualized_pnl_mean_to_stdev=six(total/n/sd*D(365).sqrt()) if sd else '',
                latest_settled_date=priced[-1]['date'])


def groups(rows, freq):
    def bucket(r):
        t = date(r['date'])
        if freq=='week':
            return t - t.weekday()*DAY
        return t.replace(day=1, month=1 if freq=='year' else t.month)
    for start, subset in groupby(rows, bucket):
        sub = list(subset)
        if freq=='week':
            end = start+6*DAY
        elif freq=='month':
            end = (start+32*DAY).replace(day=1)-DAY
        else:
            end = start.replace(month=12, day=31)
        left, right = max(start, date(rows[0]["date"])), min(end, date(rows[-1]['date']))
        fields = summary(sub)
        counts = [r['status'] for r in sub]
        days = (right-left).days+1
        done = counts.count('settled')
        fields.update(status='settled' if done==days else 'partial' if done else 'pending',
                      calendar_days=days, settled_days=done,
                      pending_days=counts.count('pending_settlement'),
                      missing_days=counts.count('missing_decision'),
                      unverified_days=counts.count('unverified_decision'),
                      out_of_record_days=days-len(sub))
        if freq=='year':
            yield signed(ANNUAL, dict(fields, year=start.year, start_date=left, end_date=right))
        else:
            yield signed(PERIOD, dict(fields, period_start=left, period_end=right, pnl=fields.get('total_pnl','')))


def output(evidence):
    old=[r for r in evidence if r['date']<=END]
    new=[r for r in evidence if r['date']>=FIRST]
    require(len(evidence)==len(old)+len(new),'Gap date')
    replay, a=points(old)
    forward, b=points(new)
    daily=replay+forward
    hist=summary(replay)
    require(len(replay)==2170 and hist['total_pnl']=='6919969.410000' and
            hist['max_pnl_drawdown']=='-280315.980000' and hist['gross_pnl']=='8131722.210000'
            and hist['awarded_mw']=='2019588.000000' and hist['placed_mw']=='4109773.500000','Historical totals')
    def periods(freq):
        return list(groups(replay,freq))+list(groups(forward,freq))
    years=periods('year')
    meta=dict(portfolio='Core',currency='USD',market_impact=False,fee_per_awarded_mwh='0.60',
              fee_stress_per_awarded_mwh='1.00',last_record=daily[-1]['date'],
              sizing_basis='Submitted quantities as modeled. Strict DA limit crossing. No award at equality.',
              historical=dict(first=BEGIN,last=END,priced_days=len(replay),results=hist,
                  evidence='Development replay. Aggregate hashes only. Original receipt times are incomplete. The recent-input screen covers 1,354 dates.'),
              outside_record=dict(first='2026-12-11',last='2026-12-14'),
              forward=dict(first_scheduled_operating_day=FIRST,last_scheduled_operating_day='2027-12-14',
                  decision_window='Before 10:00 America/New_York on the preceding calendar date.',
                  days=len(new),results=summary(forward),
                  **{k:sum(r['status']==v for r in new) for k,v in [('priced_days','settled'),('pending_days','pending_settlement'),('missing_days','missing_decision'),('unverified_days','unverified_decision')]}),
              calculation='Historical and forward cumulative amounts and drawdowns start separately at zero. Periods split at the break. Calendar days outside both series are excluded. Monday weeks. Use priced days only. No partial cash for unresolved dates.',
              units='Hourly order MW summed over both sides and hours, numerically MWh. Fill is cleared divided by submitted volume on priced days.',
              integrity='proof_id hashes sorted compact JSON of the other row fields as strings. Receipt IDs hash receipt bytes. A signed forward timestamp binds date, volume and a digest of private evidence. It cannot validate hidden orders or prices.')
    if forward:
        awaiting = [r for r in forward if r['status']=='pending_settlement']
        meta['forward'].update(awaiting_da_days=sum(not r['awarded_mw'] for r in awaiting),
                               awaiting_final_rt_days=sum(bool(r['awarded_mw']) for r in awaiting))
        meta['units'] += ' Pending daily rows show initial modeled fill when DA prices are available. Settled rows use the matched DA and final RT reports. Period totals include priced days only.'
    files={'daily.csv':table(daily,DAILY),'reconciliation.csv':table(a+b,CASH),
           'weekly.csv':table(periods('week'),PERIOD),'monthly.csv':table(periods('month'),PERIOD),
           'summary.csv':table(years,ANNUAL),'publication.json':(json.dumps(meta,indent=2,sort_keys=True)+'\n').encode()}
    return {CORE/name:content for name,content in files.items()},daily,years
