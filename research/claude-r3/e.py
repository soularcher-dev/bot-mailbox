import json,gzip,random,statistics as st,sys,datetime as dt
from collections import defaultdict
R="/home/claude/bot-mailbox/research/"
END="2025-12-31"
def D(s): return dt.date.fromisoformat(s)
def load(end=END,start="2022-01-01"):
    d=json.load(gzip.open(R+"e_daily_ohlcv.json.gz")); out={}
    for k,v in d.items():
        b=[x for x in v["bars"] if x[0]<=end]
        if b: out[k]=dict(src=v["source"],b=b)
    return out
AL={"bonk1":"bonk","floki-inu":"floki","dogelon":"dogelon-mars","popcat-sol":"popcat","binance-peg-dogecoin":"dogecoin"}
def snaps(end=END):
    r=json.load(open(R+"e_monthly_top10_raw.json"));s=[]
    for m,v in r.items():
        t=v.get("top10") or []
        if len(t)<10 or not v.get("timestamp"): continue
        z=v["timestamp"];day=dt.date(int(z[:4]),int(z[4:6]),int(z[6:8]))+dt.timedelta(1)
        if str(day)<=end: s.append((str(day),list(dict.fromkeys(AL.get(x["slug"],x["slug"]) for x in t))[:10]))
    return sorted(s)
def active(s,d):
    a=[]
    for e,c in s:
        if e<=d: a=c
        else: break
    return a
def exit_from(b,i,end,out=10):
    for t in range(i,len(b)-1):
        if t>=out and b[t][4]<min(x[3] for x in b[t-out:t]): return t+1,b[t+1][1]
    return len(b)-1,b[-1][4]
def trades(C,S,start="2023-01-01",end=END,cost=.01,up=20,out=10,delay=1):
    T=[]
    for k,v in C.items():
        b=v["b"];t=max(up,out)
        while t<len(b)-delay:
            if b[t+delay][1]>0 and b[t][0]>=start and k in active(S,b[t][0]) and b[t][4]>max(x[2] for x in b[t-up:t]):
                i=t+delay;j,px=exit_from(b,i,end,out)
                T.append(dict(c=k,i=i,j=j,a=b[i][0],z=b[j][0],p=b[i][1],r=px/b[i][1]*(1-cost)-1,src=v["src"]));t=max(j,t+1)
            else: t+=1
    return sorted(T,key=lambda x:(x["a"],x["c"]))
def wallet(T,C,bet,maxo=5,start="2023-01-01",end=END,cost=.01):
    cl={k:{x[0]:x[4] for x in v["b"]} for k,v in C.items()};cash=100;op=[];pk=100;dd=0;n=0;last={}
    d=D(start);byd=defaultdict(list)
    for t in T: byd[t["a"]].append(t)
    while str(d)<=end:
        s=str(d)
        for o in [o for o in op if o["z"]<=s]: cash+=bet*(1+o["r"]);op.remove(o)
        for t in byd[s]:
            if len(op)<maxo and cash>=bet: cash-=bet;op.append(t);n+=1
        e=cash
        for o in op: last[o["c"]]=cl[o["c"]].get(s,last.get(o["c"],o["p"]));e+=bet*last[o["c"]]/o["p"]
        pk=max(pk,e);dd=max(dd,1-e/pk);d+=dt.timedelta(1)
    cash+=sum(bet*(1+o["r"]) for o in op)
    return round(cash,1),round(dd*100,1),n
def twin(T,C,S,start="2023-01-01",end=END,cost=.01,k=40,seed=1):
    rng=random.Random(seed);pool=defaultdict(list);cache={}
    for c,v in C.items():
        b=v["b"]
        for t in range(20,len(b)-1):
            if b[t][0]>=start and c in active(S,b[t][0]): (b[t+1][1]>0 and pool[b[t+1][0][:7]].append((c,t+1)))
    out=[]
    for t in T:
        q=[]
        for _ in range(k):
            x=rng.choice(pool[t["a"][:7]])
            if x not in cache:
                b=C[x[0]]["b"];j,px=exit_from(b,x[1],end);cache[x]=px/b[x[1]][1]*(1-cost)-1
            q.append(cache[x])
        out.append(st.mean(q))
    return out
def boot(vals,key,n=5000,seed=3):
    rng=random.Random(seed);g=defaultdict(list)
    for v,k in zip(vals,key): g[k].append(v)
    ks=list(g);m=[]
    for _ in range(n):
        a=[g[rng.choice(ks)] for _ in ks];m.append(sum(map(sum,a))/sum(map(len,a)))
    m.sort();return round(m[int(.025*n)]*100,1),round(m[int(.975*n)]*100,1)
