from e import *
C=load();S=snaps();cl={k:{x[0]:x[4] for x in v["b"]} for k,v in C.items()}
for cap in (1e9,3):
    e=100;d=D("2023-01-01");hit=[]
    while str(d)<END:
        a,b=str(d),str(d+dt.timedelta(1));q=[(c,cl[c][b]/cl[c][a]-1) for c in active(S,a) if c in cl and cl[c].get(a,0)>0 and b in cl[c]]
        hit+=[(c,b,round(x,1)) for c,x in q if x>=3];q=[x for _,x in q if x<cap]
        if q:e*=1+st.mean(q)
        d+=dt.timedelta(1)
    print("cap",cap,round(e,1),hit)
