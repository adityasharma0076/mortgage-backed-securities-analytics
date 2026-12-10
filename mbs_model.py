"""Educational MBS model; no market calibration or investment recommendation."""
import math,csv
from pathlib import Path
P=300_000_000; N=360; WAC=.07; COUPON=.065; YIELD=.05
SCENARIOS={'Base':(1.5,0),'Down':(2,-.005),'Up':(1.2,.005)}
TRANCHES=(175e6,75e6,30e6,20e6)
def model(psa=1.5,shock=0,principal=P,wac=WAC,coupon=COUPON,yield_rate=YIELD):
    bal=principal; tr=[principal*x/P for x in TRANCHES]; rows=[]
    for m in range(1,N+1):
        r=wac/12; remaining=N-m+1
        payment=bal*r/(-math.expm1(-remaining*math.log1p(r))) if r else bal/remaining
        gross=bal*r; sched=min(bal,max(0,payment-gross)); cpr=min(1,.002*min(m,30)*psa); smm=1-(1-cpr)**(1/12)
        pre=(bal-sched)*smm; pp=sched+pre; interest=bal*coupon/12; end=max(0,bal-pp); df=math.exp(-(yield_rate+shock)*m/12)
        left=pp; tc=[]
        for i,b in enumerate(tr):
            pay=min(b,max(0,left)); left-=pay; tc.append((pay,b*coupon/12)); tr[i]=max(0,b-pay)
        rows.append(dict(month=m,opening=bal,cpr=cpr,smm=smm,scheduled=sched,prepaid=pre,principal=pp,interest=interest,closing=end,df=df,pv=(pp+interest)*df,po=pp*df,io=interest*df,tranches=tc))
        bal=end
    return rows
def metrics(rows):
    return dict(pv=sum(x['pv'] for x in rows),wal=sum(x['month']/12*x['principal'] for x in rows)/sum(x['principal'] for x in rows),po=sum(x['po'] for x in rows),io=sum(x['io'] for x in rows),principal=sum(x['principal'] for x in rows),tranche_pv=[sum(sum(x['tranches'][i])*x['df'] for x in rows) for i in range(4)])
def results(): return {k:metrics(model(*v)) for k,v in SCENARIOS.items()}
if __name__=='__main__':
    with open(Path(__file__).with_name('scenario_results.csv'),'w',newline='') as f:
        w=csv.writer(f);w.writerow(['Scenario','PSA multiplier','Shock','PV','WAL years','PO PV','IO PV','A PV','B PV','C PV','D PV'])
        for k,v in results().items(): w.writerow([k,*SCENARIOS[k],v['pv'],v['wal'],v['po'],v['io'],*v['tranche_pv']])
