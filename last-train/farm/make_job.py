"""make_job.py <id> [shot,shot...]  splits the film (or some shots) into short pieces for 4 machines (0 = here), balanced by the measured cost per shot (farm/cost.json)"""
import sys,json,os
sys.path.insert(0,os.path.dirname(__file__)+'/..');import film
H=os.path.dirname(os.path.abspath(__file__));only=sys.argv[2].split(',') if len(sys.argv)>2 else None;C=json.load(open(H+'/cost.json')) if os.path.exists(H+'/cost.json') else {};L=[]
for k,(n,m,a,b) in enumerate(film.SH):
    if only and n not in only:continue
    A=round(a*24);B=round(b*24) if k+1<len(film.SH) else film.NF;q=max(1,round((B-A)/48))
    for i in range(q):x,y=A+(B-A)*i//q,A+(B-A)*(i+1)//q;L.append((C.get(n,1)*(y-x),f'{x:05d}',x,y))
W=[[] for _ in range(4)];S=[0,0,0,0]
for c,*r in sorted(L,reverse=True):i=S.index(min(S));S[i]+=c;W[i].append(r)
json.dump(dict(id=sys.argv[1],work=W),open(H+'/job.json','w'));print(len(L),'pieces, seconds of drawing per machine (4 at a time):',[round(s/4) for s in S])
