from e import *
C=load();S=snaps();M=lambda x:round(st.mean(x)*100,2) if x else None
cl={k:{x[0]:x[4] for x in v["b"]} for k,v in C.items()}
days=[];d=D("2023-01-10")
while str(d)<=END: days.append(str(d));d+=dt.timedelta(1)
def idx(frac=1.0,reb=True):
    e=100.;pk=100.;dd=0;h=[(days[0],e)]
    for a,b in zip(days,days[1:]):
        r=[cl[c][b]/cl[c][a]-1 for c in active(S,a) if c in cl and cl[c].get(a,0)>0 and b in cl[c]]
        r=[x for x in r if x<3]
        if r:e*=1+frac*st.mean(r)
        pk=max(pk,e);dd=max(dd,1-e/pk);h.append((b,e))
    return h,round(e,1),round(dd*100,1)
h,e,dd=idx();print("hold top10 all money",e,dd,"| 50% of money",idx(.5)[1:],"| 25%",idx(.25)[1:])
v=[x[1] for x in h];up50={h[i][0]:v[i]>st.mean(v[i-49:i+1]) for i in range(50,len(h))}
T=trades(C,S);prev=lambda s:str(D(s)-dt.timedelta(1))
def show(lab,Q,sizes=(10,5)):
    r=[t["r"] for t in Q];w=twin(Q,C,S);o=sorted(r,reverse=True);a=[t["r"] for t in Q if t["a"]<"2024-07-01"];b=[t["r"] for t in Q if t["a"]>="2024-07-01"]
    print(lab,"| n",len(Q),"mean",M(r),"halves",M(a),M(b),"without best3",M(o[3:]),"best8",M(o[8:]),"| minus twin",round(M(r)-M(w),1),boot([x-y for x,y in zip(r,w)],[t["a"][:7] for t in Q]),"| mean CI month",boot(r,[t["a"][:7] for t in Q]),"| wallets",[wallet(Q,C,s) for s in sizes])
show("E as is",T)
show("V1 only when meme market is above its 50-day average",[t for t in T if up50.get(prev(t["a"]))])
def atr(t):
    b=C[t["c"]]["b"][t["i"]-20:t["i"]];return st.mean((x[2]-x[3])/x[4] for x in b)
med=st.median(atr(t) for t in T)
show("V2 only the calmer half of coins",[t for t in T if atr(t)<=med])
show("V3 only the top 5 by size",[t for t in T if t["c"] in active(S,prev(t["a"]))[:5]])
for s in (4,3): print("E bet",s,wallet(T,C,s))
fe=[t for t in T if "2024-02-10"<=t["a"]<="2024-03-05"];print("Feb 2024 burst:",len(fe),"trades, share of all profit",round(sum(t["r"] for t in fe)/sum(t["r"] for t in T),2))
