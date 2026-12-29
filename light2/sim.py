"""The Light Across the Water: two islands, 100 people each, 365 days, Day 1 = 1 September. A day-by-day survival simulation.
The Farm has land, animals and food, but only rainwater, no power and no medicine. The Works has a dam, power, clean water and a hospital, but almost no soil.
Real inputs: 2,100 kcal and 3 litres of drinking water a day. Illness, wounds, the infected and luck follow invented rules."""
import random,json,os
def run(seed,trade=0):
    r=random.Random(seed);H=[];ev={'farm':[],'works':[]};F=dict(p=100,sick=0.0,food=160*100.0,filt=0,wall=0.0);W=dict(p=100,food=95*100.0,wall=0.0);Z=0.0
    for d in range(1,366):
        winter=92<=d<=181;tr=trade and d>=trade
        Z=min(900,Z+r.uniform(1.0,4.2)*(1.3 if d%29 in(0,1,2) else .9));tide=d%29==14 or d%29==15 and r.random()<.3      # spring tides wash the infected in
        # ---- the Farm
        p=F['p']
        if p:
            loss=0;F['filt']=1 if d>=20 else 0;F['wall']=min(1,F['wall']+(.006 if d>=45 else 0))
            F['food']+=p*(1.25 if d<60 else .15 if winter else .55 if d<250 else 1.9)*r.uniform(.7,1.3)-p
            rate=(.020 if not F['filt'] else .0045)+(.0095 if winter else 0)                                               # bad water, then cold
            new=sum(r.random()<rate for _ in range(p));F['sick']+=new
            die=sum(r.random()<(.0016 if tr else .021) for _ in range(int(F['sick'])));rec=sum(r.random()<(.25 if tr else .050) for _ in range(int(F['sick'])))
            F['sick']=max(0,F['sick']-die-rec);loss+=die
            if die:ev['farm'].append((d,'illness',die))
            if tide and d>25:
                n=int(Z*r.uniform(.05,.16));k=int(n/11*(1-.72*F['wall'])*r.uniform(.4,1.5));hurt=int(n/9*(1-.6*F['wall'])*r.uniform(.4,1.4));F['sick']+=hurt;loss+=k;ev['farm'].append((d,'tide',k,n))
            F['p']=max(0,p-loss);F['sick']=min(F['sick'],F['p'])
        # ---- the Works
        p=W['p']
        if p:
            loss=0;W['wall']=min(1,W['wall']+.008)
            W['food']+=p*((.38 if not winter else .26)*r.uniform(.6,1.4)+(.18 if d>=70 else 0))-p*(1 if W['food']>25*p else .66)     # fishing, lamp-lit greens, rationing
            if tr and W['food']<30*p and F['food']>40*F['p']:q=min(F['food']-40*F['p'],20*p);F['food']-=q;W['food']+=q
            if W['food']<0:
                W['food']=0;n=sum(r.random()<.0062 for _ in range(p));loss+=n
                if n:ev['works'].append((d,'hunger',n))
            if tide and d>25:
                n=int(Z*r.uniform(.05,.16));k=int(n/13*(1-.8*W['wall'])*r.uniform(.4,1.5));loss+=k;ev['works'].append((d,'tide',k,n))
            W['p']=max(0,p-loss)
        H.append((d,int(Z),F['p'],int(F['sick']),max(0,round(F['food']/max(1,F['p']))),W['p'],max(0,round(W['food']/max(1,W['p'])))))
    return H,ev
if __name__=='__main__':
    R=[run(s) for s in range(1000)];Q=[run(s,1)[0] for s in range(1000)];med=lambda L:sorted(L)[len(L)//2]
    for D in(9,20,60,92,150,181,200,250,300,365):print('day',D,'farm',med([h[D-1][2] for h,_ in R]),'sick',med([h[D-1][3] for h,_ in R]),'food',med([h[D-1][4] for h,_ in R]),'works',med([h[D-1][5] for h,_ in R]),'food',med([h[D-1][6] for h,_ in R]),'| shared from day 1: farm',med([h[D-1][2] for h in Q]),'works',med([h[D-1][5] for h in Q]))
    T=[(D,med([h[D-1][2] for h,_ in R]),med([h[D-1][5] for h,_ in R])) for D in(30,60,92,150,181,250,300,365)]
    best=min(range(1000),key=lambda s:sum(abs(R[s][0][D-1][2]-a)+abs(R[s][0][D-1][5]-b) for D,a,b in T));h,e=R[best];q=Q[best];print('seed',best,'shared:',q[-1])
    for D in(1,5,9,14,20,30,43,44,60,73,92,120,150,181,199,200,220,250,300,340,364,365):print(h[D-1])
    f={}
    for k in e:
        for v in e[k]:f[(k,v[1])]=f.get((k,v[1]),0)+v[2]
    print(f);print([v for v in e['farm'] if v[1]=='tide']);print([v for v in e['works'] if v[1]=='tide'])
    json.dump(dict(seed=best,days=h,shared=q,ev=e,better=sum(b[-1][2]+b[-1][5]>a[-1][2]+a[-1][5] for (a,_),b in zip(R,Q)),med=dict(apart=med([a[-1][2]+a[-1][5] for a,_ in R]),shared=med([b[-1][2]+b[-1][5] for b in Q]))),open(os.path.dirname(os.path.abspath(__file__))+'/sim.json','w'));print(json.load(open('light/sim.json'))['better'],json.load(open('light/sim.json'))['med'])
