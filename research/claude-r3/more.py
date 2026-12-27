from e import *
C=load();S=snaps();M=lambda x:round(st.mean(x)*100,2) if x else None
bad={"doge-killer","maga","samoyedcoin","bad-idea-ai","corgiai","kishu-inu"}
T=trades(C,S)
import csv;g=[r for r in csv.DictReader(open(R+"trades.csv")) if r["strategy"]=="E"]
G={(r["token_or_slug"] if r["token_or_slug"] in C else r["asset_id"],r["entry_utc"][:10]):float(r["net_ret_primary"]) for r in g}
me={(t["c"],t["a"]):t["r"] for t in T};print("grok",len(G),"mine",len(me),"common",len(set(G)&set(me)),"max diff",max(abs(G[k]-me[k]) for k in set(G)&set(me)),"only grok",sorted(set(G)-set(me))[:6],"only mine",sorted(set(me)-set(G))[:6])
C2={k:v for k,v in C.items() if k not in bad and not v["src"].startswith("yf")}
for lab,X in (("without coins with odd prices",{k:v for k,v in C.items() if k not in bad}),("only exchange-priced coins",C2)):
    Q=trades(X,S);r=[t["r"] for t in Q];w=twin(Q,X,S);df=[a-b for a,b in zip(r,w)];print(lab,"n",len(Q),"E",M(r),"twin",M(w),"diff",M(df),"CI month",boot(df,[t["a"][:7] for t in Q]),"wallet10",wallet(Q,X,10),"wallet5",wallet(Q,X,5))
# when do entries bunch, and what does the second half look like
r2=[t for t in T if t["a"]>="2024-07-01"];print("2nd half n",len(r2),M([t["r"] for t in r2]),"CI month",boot([t["r"] for t in r2],[t["a"][:7] for t in r2]))
b=C["dogecoin"]["b"];big={"dogecoin","shiba-inu","pepe","bonk","floki","dogwifcoin","popcat","official-trump","pudgy-penguins","fartcoin","based-brett","mog-coin"}
Q=[t for t in T if t["c"] in big];print("big names",len(Q),M([t["r"] for t in Q]));Q=[t for t in T if t["c"] not in big];print("others",len(Q),M([t["r"] for t in Q]))
print({k:v["src"] for k,v in C.items()})
