"""Reconcile the dated stress evidence without changing any decisions."""
import csv
from records import D, ROOT, END, six, require, table, summary
RISK=ROOT/'data/risk'
ASSETS=ROOT/'data/docs/assets'


def read(name):
    with (RISK/name).open(encoding='utf8',newline='') as f:
        return list(csv.DictReader(f))


def output(daily):
    rows=[r for r in daily if r['date']<=END]
    stress=read('stress_daily.csv')
    execution=read('execution_daily.csv')
    require(len(stress)==len(execution)==len(rows),'Incomplete scenarios')
    for r,x,y in zip(rows,stress,execution):
        require(r['date']==x['date']==y['date'] and r['pnl']==x['base_pnl'],'Scenario date or cash')
        require(all(r[k]==y[k] for k in ('placed_mw','awarded_mw','gross_pnl','pnl')),'Execution mismatch')
        require(D(x['fee_1_pnl'])==D(r['gross_pnl'])-D(r['awarded_mw']),'Fee stress')
        require(D(y['fees'])==D(r['gross_pnl'])-D(r['pnl']) and
                0<=int(y['awards'])<=int(y['proposals']) and x['recent_input_screen'] in ['0','1'],'Execution amounts')
    require(sum(int(r['proposals']) for r in execution)==408765 and
            sum(int(r['awards']) for r in execution)==199740,'Execution counts')
    require(sum(int(r['recent_input_screen']) for r in stress)==1354,'Timing screen')
    cases=[]
    def add(case,values):
        z=[dict(r,pnl=six(v)) for r,v in zip(rows,values)]
        u=summary(z)
        months={}
        for r in z:
            key=r['date'][:7]
            months[key]=months.get(key,D(0))+D(r['pnl'])
        cases.append(dict(case_id=case,calendar_days=len(z),total_pnl=u['total_pnl'],
                     annualized_pnl=u['annualized_pnl'],max_pnl_drawdown=u['max_pnl_drawdown'],
                     worst_day_pnl=u['worst_day_pnl'],daily_sharpe=u['annualized_pnl_mean_to_stdev'],
                     positive_months=sum(v>0 for v in months.values())))
    for key in ['base_pnl','fee_1_pnl','lag_pnl','early_load_pnl','outside_maine_pnl','supply_pnl']:
        add(key,[D(x[key]) for x in stress])
    add('demand_pnl',[D(x['base_pnl'])-D(x['supply_pnl']) for x in stress])
    for fee in ['0.80','1.50']:
        add('fee_'+fee,[D(r['gross_pnl'])-D(fee)*D(r['awarded_mw']) for r in rows])
    add('timing_screen',[D(x['base_pnl'])*int(x['recent_input_screen']) for x in stress])
    values=[D(r['pnl']) for r in rows]
    best=set(sorted(range(len(values)),key=values.__getitem__)[-10:])
    add('without_best_ten',[v if i not in best else D(0) for i,v in enumerate(values)])
    require(abs(min(sum(values[i:i+365]) for i in range(len(rows)-364))-D('419765.925'))<D('.001'),'Rolling minimum')
    keys=['date','pnl','cumulative_pnl','pnl_drawdown']
    return {RISK/'stress.csv':table(cases,list(cases[0])),
            ASSETS/'isone-historical-performance-data.csv':table([{k:r[k] for k in keys} for r in rows],keys)}
