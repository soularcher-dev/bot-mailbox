from e import *
C=load();S=snaps();M=lambda x:round(st.mean(x)*100,2) if x else None
print("coins",len(C),"snapshots",len(S),"latest bar kept",max(v["b"][-1][0] for v in C.values()))
for k,v in C.items():
    b=v["b"];gap=max([(D(y[0])-D(x[0])).days for x,y in zip(b,b[1:])] or [0]);jmp=max([max(y[4]/x[4],x[4]/y[4]) for x,y in zip(b,b[1:]) if x[4]>0 and y[4]>0] or [1])
    if gap>2 or jmp>2.5: print("  check",k,v["src"],b[0][0],b[-1][0],"max gap days",gap,"max daily jump x%.1f"%jmp)
need={c for d,l in S for c in l};print("never priced",need-set(C))
T=trades(C,S);r=[t["r"] for t in T];w=twin(T,C,S);df=[a-b for a,b in zip(r,w)]
print("E n",len(T),"mean",M(r),"median",round(st.median(r)*100,1),"win",round(sum(x>0 for x in r)/len(r)*100,1))
print("twin mean",M(w),"diff",M(df)," diff CI by coin",boot(df,[t["c"] for t in T])," by month",boot(df,[t["a"][:7] for t in T]))
print("mean CI by coin",boot(r,[t["c"] for t in T]),"by month",boot(r,[t["a"][:7] for t in T]),"by quarter",boot(r,[t["a"][:4]+str((int(t["a"][5:7])-1)//3) for t in T]))
for y in ("2023","2024","2025"): 
    q=[(t["r"],x) for t,x in zip(T,w) if t["a"][:4]==y];print(y,len(q),"E",M([a for a,_ in q]),"twin",M([b for _,b in q]))
o=sorted(T,key=lambda t:-t["r"]);print("top",[(t["c"],t["a"],round(t["r"]*100)) for t in o[:8]])
for k in (1,3,5,8): print("without best",k,M([t["r"] for t in o[k:]]))
for bet in (10,5): print("wallet bet",bet,wallet(T,C,bet))
print("cost 2%",M([t["r"] for t in trades(C,S,cost=.02)]),"| one day later",M([t["r"] for t in trades(C,S,delay=2)]))
for up in (15,20,25,30):
    print("breakout",up,[ (out,len(q:=trades(C,S,up=up,out=out)),M([t["r"] for t in q])) for out in (7,10,14)])
from collections import Counter;print(Counter(t["src"].split(":")[0] for t in T))
for d,l in S: print(d,[c for c in l if c not in C]) if any(c not in C for c in l) else None
