from e import *
C=load();S=snaps();M=lambda x:round(st.mean(x)*100,2) if x else None
BAD={"doge-killer","maga","samoyedcoin","bad-idea-ai","corgiai","kishu-inu"}
def cover(b,i,out=10,stop=None):
    for t in range(i,len(b)-1):
        if stop and b[t][2]>=b[i][1]*(1+stop): return t,max(b[i][1]*(1+stop),b[t][1])
        if b[t][4]>max(x[2] for x in b[t-out:t]): return t+1,b[t+1][1]
    return len(b)-1,b[-1][4]
def shorts(names=None,cost=.01,stop=.25,lo=20,twinpool=None):
    T=[];P=defaultdict(list)
    for k,v in C.items():
        if k in BAD or (names and k not in names): continue
        b=v["b"];busy=-1
        for t in range(20,len(b)-1):
            if b[t][0]<"2023-01-01" or b[t+1][1]<=0 or k not in active(S,b[t][0]): continue
            j,px=cover(b,t+1,stop=stop);r=1-px/b[t+1][1]-cost;P[b[t+1][0][:7]].append(r)
            if t>busy and b[t][4]<min(x[3] for x in b[t-lo:t]): T.append((k,b[t+1][0],r));busy=j
    w=[st.mean(P[a[:7]]) for _,a,_ in T];return sorted(T,key=lambda x:x[1]),w
for lab,nm in (("all top-10 coins",None),("only DOGE SHIB PEPE",{"dogecoin","shiba-inu","pepe"})):
  for stop in (.25,None):
    T,w=shorts(nm,stop=stop);r=[x[2] for x in T];m=[x[1][:7] for x in T]
    print("SHORT",lab,"stop",stop,"n",len(r),"mean",M(r),"halves",M([x[2] for x in T if x[1]<"2024-07-01"]),M([x[2] for x in T if x[1]>="2024-07-01"]),"| any day, same months",M(w),"| CI month",boot(r,m),"worst",round(min(r)*100))
print("contract sizes $: DOGE",5000*.05014,"SHIB",10000*.00535,"PEPE",100000*.003917)
print("funding on DOGE contract at 0.0011%/h, $/yr",round(5000*.05014*.000011*8760,1))
