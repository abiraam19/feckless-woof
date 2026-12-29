"""Walls vs. Wheels: a day-by-day survival simulation. 100 people a side, the same supplies, 365 days, Day 1 = 1 June.
Real-world inputs: 3 litres of drinking water and 2,100 kcal per person per day; potatoes 770 kcal/kg, about 20 t per hectare, about 105 days to harvest.
Everything about the infected, injuries and luck is an invented rule."""
import random,json,sys,os
def run(seed):
    r=random.Random(seed);H=[];G={k:dict(p=100,food=4000.0,sick=0,def_=0.0,ev=[]) for k in('walls','wheels')};Z=400.0
    for d in range(1,366):
        season=0 if d<=92 else 1 if d<=183 else 2 if d<=273 else 3            # summer, autumn, winter, spring
        Z=min(2400,Z*(1.010 if season!=2 else 1.003)+r.uniform(0,3))         # the infected keep arriving from the drowned city
        big=d in(150,300)
        for k,g in G.items():
            if g['p']<=0:continue
            A=k=='walls';p=g['p'];loss=0
            g['food']-=p*(1 if g['food']>18*p else .62)                               # rationing
            if A:
                g['def_']=min(1,g['def_']+(.012 if d>=6 else 0)*(p/100))
                g['food']+=p*(.40 if season<2 else .12)*r.uniform(.6,1.4)          # fishing, eggs, traps
                if d==112:g['food']+=1.2*20000*770/2100*r.uniform(.7,1.15);g['ev'].append((d,'harvest'))
                noise=.55+(.45 if d>=90 else 0)                                     # hammering, then the water wheel
            else:
                g['food']+=p*(1.00 if season==0 else .74 if season==1 else .40 if season==2 else .95)*r.uniform(.55,1.45)      # hunt, fish, raid
                noise=.35;
                if r.random()<.030+(.012 if season==2 else 0):n=1+int(r.expovariate(1/1.5));loss+=n;g['ev'].append((d,'raid',n))   # a supply run goes wrong
            if r.random()<Z*noise/42000 or big:                                    # an attack
                h=(Z*r.uniform(.45,.65) if big else Z*r.uniform(.02,.12));s=(1-.93*g['def_']) if A else .40
                n=int(h/38*s*r.uniform(.4,1.5));n=min(n,int(p*.35));loss+=n
                if A:g['def_']=max(0,g['def_']-h/5200)
                if n or big:g['ev'].append((d,'horde' if big else 'attack',n,int(h)))
            if season>=1 and r.random()<.012:n=r.randint(1,4);loss+=n;g['ev'].append((d,'sickness',n))
            if g['food']<0:
                n=(1 if r.random()<.35 else 0);loss+=n;g['food']=0;n and g['ev'].append((d,'hunger',n))
            g['p']=max(0,p-loss)
        H.append((d,int(Z),G['walls']['p'],round(G['walls']['food']/max(1,G['walls']['p'])),G['wheels']['p'],round(G['wheels']['food']/max(1,G['wheels']['p']))))
    return H,{k:g['ev'] for k,g in G.items()}
if __name__=='__main__':
    R=[run(s) for s in range(1000)];m=lambda f:sorted(f(h) for h,_ in R)
    for D in(60,149,151,180,365):print('day',D,'median walls',m(lambda h:h[D-1][2])[500],'wheels',m(lambda h:h[D-1][4])[500],'infected',m(lambda h:h[D-1][1])[500],'walls ahead',sum(h[D-1][2]>h[D-1][4] for h,_ in R),'food',m(lambda h:h[D-1][3])[500],m(lambda h:h[D-1][5])[500])
    print('wiped out by 365: walls',sum(h[-1][2]==0 for h,_ in R),'wheels',sum(h[-1][4]==0 for h,_ in R))
    T=[(D,m(lambda h:h[D-1][2])[500],m(lambda h:h[D-1][4])[500]) for D in(30,60,90,120,149,151,180,240,300,365)]
    best=min(range(1000),key=lambda s:sum(abs(R[s][0][D-1][2]-a)+abs(R[s][0][D-1][4]-b) for D,a,b in T));h,e=R[best];print('typical run: seed',best)
    for D in(1,10,30,40,60,90,111,113,130,149,150,151,170,180,181,210,250,299,300,301,340,365):print(h[D-1])
    for k in e:print(k,e[k])
    json.dump(dict(seed=best,days=h,ev=e,ahead180=sum(q[179][2]>q[179][4] for q,_ in R),ahead365=sum(q[-1][2]>q[-1][4] for q,_ in R),wiped=[sum(q[-1][2]==0 for q,_ in R),sum(q[-1][4]==0 for q,_ in R)]),open(os.path.dirname(os.path.abspath(__file__))+'/sim.json','w'))
