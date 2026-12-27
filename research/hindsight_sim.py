# Toy: coins with NO edge (fair-game prices). Pick coins the way a "trending/top pools today" list does. Run Grok's rule A.
import numpy as np
rng=np.random.default_rng(7)
H=1360; SPLIT=1020; N=6000; COST=.021
def run(pick_mode,reps=12):
    I=[];O=[]
    for _ in range(reps):
        vol=rng.uniform(.02,.05,N)[:,None]
        z=rng.standard_t(4,(N,H))/np.sqrt(2)
        lr=np.clip(vol*z,-.6,.6); r=np.exp(lr); r/=r.mean(1,keepdims=True) if False else np.exp(vol**2/2)
        r=r/r.mean()                               # zero expected return per hour
        p=np.cumprod(r,1); v=np.exp(.8*np.abs(z)+rng.normal(0,.5,(N,H)))
        r14=p[:,-1]/p[:,SPLIT]
        if pick_mode=="random": idx=rng.choice(N,126,False)
        else:
            alive=p[:,-1]/p[:,0]>.25               # dead coins drop off the list
            w=np.where(alive,np.clip(r14,0,20)**PW,0); idx=rng.choice(N,126,False,p=w/w.sum())
        for k in idx:
            P,V=p[k],v[k]; t=24
            while t<H-2:
                if P[t]>P[t-24:t].max() and V[t]>2*np.median(V[t-24:t]):
                    e=P[t]; pk=e; j=t+1
                    while j<min(t+73,H-1):
                        if P[j]<=pk*.8: break
                        pk=max(pk,P[j]); j+=1
                    g=P[j]/e-1-COST; (I if t<SPLIT else O).append(g); t=j+1
                else: t+=1
    return len(I)/reps,np.mean(I)*100,len(O)/reps,np.mean(O)*100

for PW,lab in ((0,"only: dead coins missing"),(.25,"light tilt to recent risers"),(.5,"medium tilt"),(1.0,"strong tilt")):
    print(lab,"| older 3 quarters mean %.2f%% (%.0f/run) | newest quarter mean %.2f%% (%.0f/run)"%((lambda a:(a[1],a[0],a[3],a[2]))(run("x"))))
print("random coins, no hindsight | older %.2f%% | newest %.2f%%"%((lambda a:(a[1],a[3]))(run("random"))))
