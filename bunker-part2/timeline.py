"""Places each recorded passage untouched and derives sentence and word times from the recording."""
import json,re,difflib,sys
from script import L,PASS
D=sys.argv[1] if len(sys.argv)>1 else 'dub'
GAP=dict(P1=.55,P2=.6,P3=.6,P4=.65,P5=.6,P6=.35,P7=.95,P8=.65,P9=.7,P10=.45,P11=.55,P12=.9)
N={'1':'one','2':'two','3':'three','4':'four','7':'seven','14':'fourteen','21':'twenty one','30':'thirty'}
cl=lambda v:re.sub('[^a-z0-9 ]','',v.lower().replace('-',' ')).strip()
TX={l[0]:l[-1] for l in L};t=.3;o=[];P=[];an=tot=0
import soundfile as sf
for pid,ids,_,_ in PASS:
    J=json.load(open(f'{D}/{pid}.json'));H=[]
    for v,a,b in J['words']:
        p=' '.join(N.get(q,q) for q in cl(v).split()).split();H+=[(z,a+(b-a)*i/len(p),b) for i,z in enumerate(p)]
    ws=[(i,j,v) for i in ids for j,v in enumerate(TX[i].split())];Q=[(z,n) for n,(_,_,v) in enumerate(ws) for z in cl(v).split()];S={};E={}
    for m in difflib.SequenceMatcher(None,[z for z,_ in Q],[h[0] for h in H],autojunk=False).get_matching_blocks():
        for j in range(m.size):n=Q[m.a+j][1];S.setdefault(n,H[m.b+j][1]);E[n]=H[m.b+j][2]
    an+=len(S);tot+=len(ws);end=H[-1][2];S.setdefault(0,H[0][1]);ks=sorted(S)+[len(ws)];S[len(ws)]=end
    for p,q in zip(ks,ks[1:]):
        for i in range(p+1,q):S[i]=S[p]+(S[q]-S[p])*(i-p)/(q-p)
    for i in ids:
        k=[n for n,w in enumerate(ws) if w[0]==i];last=k[-1];b=E.get(last,S[last+1]);b=max(b,S[last]+.15)
        o.append(dict(id=i,a=round(t+S[k[0]],3),b=round(t+b,3),text=TX[i],w=[round(t+S[n],3) for n in k]))
    P.append(dict(id=pid,at=round(t,3)));t=t+end+GAP[pid]
json.dump(dict(dur=round(t,2),passages=P,dir=D,lines=o),open('timeline.json','w'));s=sum(x['b']-x['a'] for x in o)
print('dur',round(t,2),'speaking words/s',round(tot/s,2),'overall',round(tot/t,2),'| anchored',an,'of',tot)
bad=[(x['id'],i) for x in o for i in range(1,len(x['w'])) if x['w'][i]<x['w'][i-1]];print('out-of-order words',bad)
