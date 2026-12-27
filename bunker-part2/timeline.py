"""Slows the narration slightly and writes exact sentence and word timings to timeline.json."""
import json,subprocess,soundfile as sf,re,difflib
from script import L
t=.45;o=[]
for id,ex,gap,text in L:
    ws=text.split();x,sr=sf.read(f'vo/{id}.wav');d=len(x)/sr;W=json.load(open(f'vo/{id}.json')) if id!='r1' else None
    k=1. if id=='r1' else max(.8,min(.97,d/(len(ws)/2.45)));D=d/k
    if W and len(W)==len(ws):st=[v[1] for v in W]
    else:
        c=[len(re.sub('[^A-Za-z0-9]','',v))+1.6+(2 if v[-1] in ',.!?' else 0) for v in ws];st=[sum(c[:i])/sum(c)*d for i in range(len(ws))]
        if W:
            n=lambda v:re.sub('[^a-z0-9]','',v.lower())
            for m in difflib.SequenceMatcher(None,[n(v) for v in ws],[n(v[0]) for v in W]).get_matching_blocks():
                for j in range(m.size):st[m.a+j]=W[m.b+j][1]
    st[0]=0
    o.append(dict(id=id,a=round(t,3),b=round(t+D,3),text=text,k=round(k,4),w=[round(t+v/k,3) for v in st]));t+=D+gap+.05
json.dump(dict(dur=round(t+.15,2),lines=o),open('timeline.json','w'));n=sum(len(l[3].split()) for l in L);print('dur',round(t+.15,2),'words/s overall',round(n/t,2),'exact word timing',sum(1 for l in L if l[0]!='r1' and len(json.load(open(f'vo/{l[0]}.json')))==len(l[3].split())),'of',len(L)-1)
