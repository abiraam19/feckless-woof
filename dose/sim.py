"""One Dose a Day: three identical villages of 100 people, the same meetings, the same sick trader, one dose a day for 30 days. Only the rule for who gets the dose changes.
Invented rules: a person can pass it on from the day after infection, looks healthy for 2 days, and turns after 5 sick days without a dose. A dose cures the sick and protects for good. Those who turn leave by the gate and attack the wall at night."""
import random,json,os
N=100;DAYS=30
# who lives in a village: 0-2 lab, 3-22 guards, 23-34 market and well (they meet the most people), 35-99 everyone else
ROLE=['lab']*3+['guard']*20+['market']*12+['home']*65
HOUSE=[i%25 for i in range(N)]
def people(r):
    W=[]
    for i in range(N):W.append({'lab':2,'guard':2,'market':9,'home':1.6}[ROLE[i]]*r.uniform(.7,1.3))
    return W
def meets(r,W):                                     # today's meetings: households, then strangers in proportion to how busy each person is
    E=set()
    for i in range(N):
        for j in range(i):
            if HOUSE[i]==HOUSE[j] and r.random()<.55:E.add((j,i))
    T=sum(W)
    for _ in range(int(T*MF)):
        a,b=r.choices(range(N),W,k=2)
        if a!=b:E.add((min(a,b),max(a,b)))
    return sorted(E)
MF,PA,PB,GH=.40,.09,.14,1.8
def run(seed,rule,full=False):
    r0=random.Random(seed);W=people(r0);ME=[meets(r0,W) for _ in range(DAYS)];U=[{e:r0.random() for e in m} for m in ME]     # the same luck for every village
    q=random.Random(seed*7+1);AT=[q.uniform(.6,1.4) for _ in range(DAYS)];PK=[[q.random() for _ in range(N)] for _ in range(DAYS)]
    st=[0]*N;day=[0]*N;im=[0]*N;gone=[0]*N;T0=[23+seed%12,35+seed%60,35+(seed*7+13)%60];T0=list(dict.fromkeys(T0));outside=6;H=[];INF=[(1,-1,i) for i in T0]
    for i in T0:st[i]=1                              # the same sick trader comes through every gate on day 1
    DO=[];rank=sorted(range(N),key=lambda i:-W[i])
    for d in range(1,DAYS+1):
        # meetings
        new=[]
        for (a,b) in ME[d-1]:
            for x,y in((a,b),(b,a)):
                if st[x]==1 and day[x]>=1 and st[y]==0 and not im[y] and not gone[x] and not gone[y] and U[d-1][(a,b)]<(PA if day[x]<=2 else PB):new.append((x,y))
        for x,y in new:
            if st[y]==0:st[y]=1;day[y]=0;INF.append((d,x,y))
        # the dose
        lab=any(ROLE[i]=='lab' and not gone[i] and not(st[i]==1 and day[i]>2) for i in range(3));c=None
        sick=[i for i in range(N) if st[i]==1 and day[i]>2 and not gone[i]]
        if lab:
            if rule=='sick':c=max(sick,key=lambda i:(day[i],W[i]),default=None)
            else:
                pool=[i for i in range(3,23)] if rule=='guard' else rank
                c=next((i for i in pool if not im[i] and not gone[i]),None)
                if c is None:c=max(sick,key=lambda i:(day[i],W[i]),default=None)
            if c is not None:st[c]=0;im[c]=1;day[c]=0
            DO.append((d,c))
        # turning
        for i in range(N):
            if st[i]==1 and not gone[i]:
                day[i]+=1
                if day[i]>7:gone[i]=1;st[i]=2;outside+=1
        # the night attack: every infected outside pushes, healthy guards hold
        g=sum(1 for i in range(3,23) if not gone[i] and not(st[i]==1 and day[i]>2));outside+=.4;p=outside*AT[d-1];h=max(0,p-g*GH);bit=int(h/4)
        if bit:
            for i in sorted((i for i in range(N) if not gone[i] and not im[i] and st[i]==0),key=lambda i:PK[d-1][i])[:bit]:st[i]=1;day[i]=0;INF.append((d,-2,i))
        s=''.join('4' if gone[i] else '3' if im[i] else '2' if st[i]==1 and day[i]>2 else '1' if st[i]==1 else '0' for i in range(N))
        H.append((d,N-sum(gone),s.count('2'),s.count('1'),round(outside),g,bit,s if full else ''))
    return H,INF,DO,ME,W
RU=('sick','guard','meet')
if __name__=='__main__':
    med=lambda L:sorted(L)[len(L)//2];R=[[run(s,k)[0] for k in RU] for s in range(1000)]
    for D in(3,5,7,10,14,20,25,30):print(D,[(med([r[k][D-1][1] for r in R]),med([r[k][D-1][2]+r[k][D-1][3] for r in R]),med([r[k][D-1][4] for r in R]),med([r[k][D-1][6] for r in R])) for k in range(3)])
    w=[0,0,0];tie=0
    for r in R:
        a=[r[k][-1][1] for k in range(3)];m=max(a)
        if a.count(m)>1:tie+=1
        else:w[a.index(m)]+=1
    print('wins',w,'ties',tie,'mean',[sum(r[k][-1][1] for r in R)/1000 for k in range(3)])
if __name__=='__main__':
    med=lambda L:sorted(L)[len(L)//2];R=[[run(s,k)[0] for k in RU] for s in range(1000)];DS=(5,7,10,12,14,16,18,20,25,30);M=[[med([r[k][D-1][1] for r in R]) for k in range(3)] for D in DS]
    w=dict(sick=0,guard=0,meet=0,tie=0)
    for r in R:
        e=[x[-1][1] for x in r];m=max(e);w['tie' if e.count(m)>1 else RU[e.index(m)]]+=1
    print(w,'median',dict(zip(DS,M)))
    def sc(s):
        e=[x[-1][1] for x in R[s]]
        return sum(abs(R[s][k][D-1][1]-M[i][k]) for i,D in enumerate(DS) for k in range(3))
    b=min(range(1000),key=sc);print('seed',b,sc(b));o={}
    for k in RU:
        H,INF,DO,ME,W=run(b,k,True);o[k]=dict(days=H,inf=INF,dose=DO);print(k);[print(*h[:7],'dose',dict(DO).get(h[0])) for h in H]
    print('trader meets',[i for d,a,i in o['sick']['inf'] if a==-1],'busy',sorted(range(N),key=lambda i:-W[i])[:12])
    json.dump(dict(seed=b,wins=w,med=dict(zip(DS,M)),role=ROLE,house=HOUSE,W=[round(x,2) for x in W],meets=[m for m in ME],v=o),open(os.path.dirname(os.path.abspath(__file__))+'/sim.json','w'))
