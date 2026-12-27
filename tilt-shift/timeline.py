"""Turns the recorded passages into exact timing. usage: timeline.py <film>
Recordings are never stretched; where the story needs silence, a passage is split at its own quietest moment between sentences."""
import json,re,difflib,sys,os,importlib.util
import numpy as np,soundfile as sf
H=os.path.dirname(os.path.abspath(__file__));F=sys.argv[1];sp=importlib.util.spec_from_file_location('s',f'{H}/{F}/script.py');M=importlib.util.module_from_spec(sp);sp.loader.exec_module(M)
N={'307':'three oh seven','99':'ninety nine','100':'one hundred','101':'one hundred and one','30':'thirty','60':'sixty','90':'ninety','40':'forty','9':'nine','1':'one','2':'two','3':'three','4':'four','5':'five'}
cl=lambda v:re.sub('[^a-z0-9 ]','',v.lower().replace('-',' ')).strip();TX=dict(M.L);t=M.START;o=[];seg=[];an=tot=0;mock=0
for pid,ids,_ in M.PASS:
    ws=[(i,v) for i in ids for v in TX[i].split()];tot+=len(ws);f=f'{H}/{F}/dub/{pid}'
    if not os.path.exists(f+'.json'):
        mock+=1;p=0;W=[]
        for i,v in ws:W.append((p,p+.3));p+=.36+.3*(v[-1] in '.?!')
        x=None
    else:
        J=json.load(open(f+'.json'));R=[]
        for v,a,b in J['words']:
            if R and re.match(r'^[:,.]\d',v):R[-1]=[R[-1][0]+v[1:],R[-1][1],b]
            elif R and cl(v)=='light' and cl(R[-1][0])=='street':R[-1]=['streetlight',R[-1][1],b]
            else:R.append([re.sub(r'(\d)[:.](\d)',r'\1\2',v),a,b])
        hh=[]
        for v,a,b in R:
            p=' '.join(N.get(q,q) for q in cl(v).split()).split();hh+=[(z,a+(b-a)*i/len(p),a+(b-a)*(i+1)/len(p)) for i,z in enumerate(p)]
        Q=[(z,n) for n,(_,v) in enumerate(ws) for z in cl(v).split()];S={};E={}
        for m in difflib.SequenceMatcher(None,[z for z,_ in Q],[h[0] for h in hh],autojunk=False).get_matching_blocks():
            for j in range(m.size):n=Q[m.a+j][1];S.setdefault(n,hh[m.b+j][1]);E[n]=hh[m.b+j][2]
        an+=len(S);S.setdefault(0,hh[0][1]);end=hh[-1][2];ks=sorted(S)+[len(ws)];S[len(ws)]=end
        for p,q in zip(ks,ks[1:]):
            for i in range(p+1,q):S[i]=S[p]+(S[q]-S[p])*(i-p)/(q-p)
        W=[(S[n],E.get(n,S[n+1])) for n in range(len(ws))];x,sr=sf.read(f+'.wav');e=np.convolve(x**2,np.ones(int(.03*sr))/int(.03*sr),'same')
    cut=0;end=(len(x)/sr) if x is not None else W[-1][1]+.2
    for q,i in enumerate(ids):
        k=[n for n,w in enumerate(ws) if w[0]==i];a,b=W[k[0]][0],max(W[k[-1]][1],W[k[-1]][0]+.12);last=q==len(ids)-1
        if last:c=end
        else:
            nx=W[k[-1]+1][0];c=(b+nx)/2
            if x is not None:lo,hi=int(max(b-.08,W[k[-1]][0]+.15)*sr),int((nx+.03)*sr);c=(lo+int(np.argmin(e[lo:hi])))/sr if hi>lo+10 else c
        o.append(dict(id=i,a=round(t+a-cut,3),b=round(t+b-cut,3),text=TX[i],w=[round(t+W[n][0]-cut,3) for n in k]));seg.append(dict(p=pid,s=round(cut,4),e=round(c,4),at=round(t,4)));g=M.GAP.get(i,0);t+=(b-cut+g) if last else (c-cut+g);cut=c
json.dump(dict(dur=round(t,2),seg=seg,lines=o),open(f'{H}/{F}/timeline.json','w'))
with open(f'{H}/{F}/timeline.txt','w') as f:
    f.write(f'dur {t:.3f}\n')
    for l in o:f.write(' '.join([l['id'],str(l['a']),str(l['b'])]+[str(w) for w in l['w']])+'\n')
print(F,'dur',round(t,1),'speech',round(sum(l['b']-l['a'] for l in o),1),'anchored',an,'of',tot,'mock passages',mock,'| disorder',[l['id'] for l in o if l['w']!=sorted(l['w'])])
