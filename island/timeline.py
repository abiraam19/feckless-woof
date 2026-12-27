"""Slows the narration slightly and writes exact sentence and word timings to timeline.json."""
import json,subprocess,soundfile as sf,re,difflib
from script import L
t=.35;o=[];AN=[]
for id,ex,gap,text in L:
    ws=text.split();x,sr=sf.read(f'vo/{id}.wav');d=len(x)/sr;W=json.load(open(f'vo/{id}.json')) if id!='r1' else None
    k=1. if id=='r1' else max(.88,min(1.2,d/(len(ws)/3.05)));D=d/k
    if W and len(W)==len(ws):st=[v[1] for v in W]
    else:
        c=[len(re.sub('[^A-Za-z0-9]','',v))+1.6+(2 if v[-1] in ',.!?' else 0) for v in ws];st=[sum(c[:i])/sum(c)*d for i in range(len(ws))]
        if W:
            n=lambda v:re.sub('[^a-z0-9]','',v.lower())
            for m in difflib.SequenceMatcher(None,[n(v) for v in ws],[n(v[0]) for v in W]).get_matching_blocks():
                for j in range(m.size):st[m.a+j]=W[m.b+j][1]
    if W:  # anchor on words the recogniser matched, spread the rest between anchors
        N={'10000':'ten thousand','90':'ninety','8000':'eight thousand','3000':'three thousand','100':'one hundred','1200':'twelve hundred','1500':'fifteen hundred','1850':'eighteen fifty','1925':'nineteen twenty five','1985':'nineteen eighty five','bc':'b c','1':'one','2':'two','3':'three'}
        g=[]
        for v,a0,b0 in W:
            q=re.sub('[^a-z0-9 ]','',v.lower().replace('-',' ')).strip()
            if g and q.isdigit() and v.strip().startswith(',') and g[-1][0].isdigit():g[-1]=[g[-1][0]+q,g[-1][1],b0]
            else:g.append([q,a0,b0])
        H=[]
        for q,a0,b0 in g:
            p=N.get(q,q).split();H+=[(z,a0+(b0-a0)*i/len(p)) for i,z in enumerate(p)]
        Q=[(z,i) for i,v in enumerate(ws) for z in re.sub('[^a-z0-9 ]','',v.lower().replace('-',' ')).split()];K={0:0.}
        for m in difflib.SequenceMatcher(None,[z for z,_ in Q],[z for z,_ in H],autojunk=False).get_matching_blocks():
            for j in range(m.size):K.setdefault(Q[m.a+j][1],H[m.b+j][1])
        ks=sorted(K);ks=[x for i,x in enumerate(ks) if i==0 or K[x]>max(K[y] for y in ks[:i])];K={x:K[x] for x in ks};K[len(ws)]=d;ks.append(len(ws));wt=[len(v)+1.5 for v in ws]
        for p,q in zip(ks,ks[1:]):
            for i in range(p,q):st[i]=K[p]+(K[q]-K[p])*sum(wt[p:i])/sum(wt[p:q])
        AN.append((id,len(ks)-1,len(ws)))
    st[0]=0
    o.append(dict(id=id,a=round(t,3),b=round(t+D,3),text=text,k=round(k,4),w=[round(t+v/k,3) for v in st]));t+=D+gap
json.dump(dict(dur=round(t+.15,2),lines=o),open('timeline.json','w'))
n=sum(len(l[3].split()) for l in L);s=sum(x['b']-x['a'] for x in o);print('dur',round(t+.15,2),'words/s speaking',round(n/s,2),'| words anchored to audio',sum(a[1] for a in AN),'of',n,[a for a in AN if a[1]<a[2]])
