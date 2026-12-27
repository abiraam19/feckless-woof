import json,os,script as M
H=os.path.dirname(os.path.abspath(__file__));GAP=dict(p01=.8,p02=.9,p03=1.1,p04=1.,p05=.9,p06=1.4,p07=1.1,p08=1.1,p09=1.,p10=.9,p11=1.,p12=1.6)
t=.12;L=[];seg=[];mock=[]
for pid,ref,_,ls in M.PASS:
    f=f'{H}/dub/{pid}.json';txt=ls[0][1]
    if os.path.exists(f):W=json.load(open(f))['words']
    else:mock.append(pid);ws=txt.split();W=[(w,.05+i*.36,.05+i*.36+.3) for i,w in enumerate(ws)]
    M_=[]
    for w in W:
        if w[0][0]==',':M_[-1]=[M_[-1][0]+w[0],M_[-1][1],w[2]]
        else:M_.append(list(w))
    W=M_
    s=max(0,W[0][1]-.06);e=W[-1][2]+.12;at=t
    seg.append(dict(p=pid,s=s,e=e,at=at));L.append(dict(id=ls[0][0],text=' '.join(w[0] for w in W),a=round(at,3),b=round(at+W[-1][2]-s,3),w=[round(at+w[1]-s,3) for w in W],e=[round(at+w[2]-s,3) for w in W],t=[w[0] for w in W]));t=at+W[-1][2]-s+GAP[pid]
json.dump(dict(dur=round(t,2),seg=seg,lines=L),open(H+'/timeline.json','w'));print('dur',round(t,2),'mock',mock)
