"""Places each recorded passage untouched and derives sentence and word times from the recording."""
import json,re,difflib,sys
from script import L,PASS
D=sys.argv[1] if len(sys.argv)>1 else 'dub'
GAP=dict(P1=.55,P2=.5,P3=.6,P4=.55,P5=.7,P6=.55,P7=.55,P8=.55,P9=.6,P10=.55,P11=.6,P12=.7,P13=.65,P14=1.0)
N={'10000':'ten thousand','90':'ninety','8000':'eight thousand','3000':'three thousand','100':'one hundred','1200':'twelve hundred','1500':'fifteen hundred','1850':'eighteen fifty','1925':'nineteen twenty five','1985':'nineteen eighty five','bc':'b c','1':'one','2':'two','3':'three'}
cl=lambda v:re.sub('[^a-z0-9 ]','',v.lower().replace('-',' ')).strip()
TX={l[0]:l[-1] for l in L};t=.3;o=[];P=[];an=tot=0
import soundfile as sf
for pid,ids,_,_ in PASS:
    J=json.load(open(f'{D}/{pid}.json'));H=[]
    W=[]
    for v,a,b in J['words']:
        if W and v.startswith(',') and W[-1][0].isdigit():W[-1]=[W[-1][0]+cl(v),W[-1][1],b]
        elif W and cl(v)=='city' and cl(W[-1][0])=='mega':W[-1]=['megacity',W[-1][1],b]
        else:W.append([v,a,b])
    for v,a,b in W:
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
