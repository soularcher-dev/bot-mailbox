import gzip,json,csv,datetime as dt,random,statistics as st
from collections import defaultdict
R="/home/claude/bot-mailbox/research/";U=lambda s:int(dt.datetime.fromisoformat(s).replace(tzinfo=dt.timezone.utc).timestamp())
S0,E0=U("2026-07-02"),U("2026-11-13")
A={r["pool_address"]:r for r in csv.DictReader(open(R+"june-cohort.csv"))};d=json.load(gzip.open(R+"hourly_data.json.gz"))
def ex(b,i):
    e=b[i][1];pk=e
    for j in range(i,min(i+72,len(b))):
        if j>i and b[j][1]<=pk*.8:return j,b[j][1]
        if b[j][3]<=pk*.8:return j,pk*.8
        pk=max(pk,b[j][2])
    j=min(i+71,len(b)-1);return j,b[j][4]
T=[];pool=defaultdict(list);H=0
for p,v in d.items():
    m={int(x[0]):x for x in v["bars"] if x[0]<E0};b=[];t=min(m);last=None
    while t<=max(m):
        if t in m:last=m[t][4];b.append(m[t])
        else:b.append([t,last,last,last,last,0])
        t+=3600
    a=A[p];L,P,f=float(a["anchor_liquidity_usd"]),float(a["anchor_price_usd"]),U(a["first_seen_utc"]);busy=-1
    for t in range(24,len(b)-1):
        w=b[t-24:t];vol=sum(x[5] for x in b[t-23:t+1])
        if b[t][0]<S0 or b[t][0]<f+259200 or L*(max(b[t][4],0)/P)**.5<50000 or vol<25000: continue
        H+=1;j,px=ex(b,t+1);r=px/b[t+1][1]*.97-1;wk=(b[t][0]-345600)//604800;pool[wk].append(r)
        if t>busy and b[t][4]>max(x[2] for x in w) and b[t][5]>2*st.median(x[5] for x in w): T.append((p,wk,r,b[t][0]));busy=j
r=[x[2] for x in T];print("eligible hours",H,"coins",len({x[0] for x in T}),"trades",len(T),"mean",round(st.mean(r)*100,2),"win",round(sum(x>0 for x in r)/len(r)*100,1))
print("average of ALL eligible entries, same weeks",round(st.mean([st.mean(pool[x[1]]) for x in T])*100,2),"| per coin",sorted(((sum(1 for y in T if y[0]==c),round(st.mean([y[2] for y in T if y[0]==c])*100,1)) for c in {x[0] for x in T}),reverse=True))
