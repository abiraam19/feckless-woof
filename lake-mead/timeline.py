import json,os,script as M
H=os.path.dirname(os.path.abspath(__file__));GAP=dict(p01=.55,p02=.3,p03=.35,p04=.4,p05=.35,p06=1.25,p07=.75,p08=.35,p09=.3,p10=.4,p11=.65,p12=1.15)
t=.12;L=[];seg=[];mock=[]
for pid,ref,_,ls in M.PASS:
    f=f'{H}/dub/{pid}.json';txt=ls[0][1]
    if os.path.exists(f):W=json.load(open(f))['words']
    else:mock.append(pid);ws=txt.split();W=[(w,.05+i*.36,.05+i*.36+.3) for i,w in enumerate(ws)]
    s=max(0,W[0][1]-.06);e=W[-1][2]+.12;at=t
    seg.append(dict(p=pid,s=s,e=e,at=at));L.append(dict(id=ls[0][0],text=' '.join(w[0] for w in W),a=round(at,3),b=round(at+W[-1][2]-s,3),w=[round(at+w[1]-s,3) for w in W],e=[round(at+w[2]-s,3) for w in W],t=[w[0] for w in W]));t=at+W[-1][2]-s+GAP[pid]
json.dump(dict(dur=round(t,2),seg=seg,lines=L),open(H+'/timeline.json','w'));print('dur',round(t,2),'mock',mock)
