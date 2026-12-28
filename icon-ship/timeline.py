"""Times the film from the recorded words. Before the recordings exist it uses an estimate, so the picture can be built."""
import json,os,re,script as M
H=os.path.dirname(os.path.abspath(__file__));GAP=dict(hook=1.9,size=.8,power=.8,pods=.8,water=.8,pearl=.8,dome=.8,tip=1.1,end=2.6);t=.35;L=[];seg=[]
if any(os.path.exists(f'{H}/dub/{p[0]}.json') for p in M.PASS):
    import numpy as np,soundfile as sf
    from scipy.ndimage import uniform_filter1d as uf
    os.makedirs(H+'/dub2',exist_ok=True);import difflib
for pid,_,_,ls in M.PASS:
    want=ls[0][1].split();f=f'{H}/dub/{pid}.json'
    if not os.path.exists(f):
        x=t;w=[];e=[]
        for q in want:w.append(round(x,3));d=.17+.042*len(q);x+=d;e.append(round(x-.03,3));x+=.28 if q[-1] in '.?' else .12 if q[-1]==',' else 0
        L.append(dict(id=pid,a=t,b=e[-1],w=w,e=e,t=want));t=e[-1]+GAP[pid];continue
    x,sr=sf.read(f'{H}/dub/{pid}.wav');R=[list(q) for q in json.load(open(f))['words']]
    e=np.sqrt(uf(x**2,int(.02*sr)).clip(0));q=e<np.percentile(e,95)*.04;on=np.flatnonzero(~q);a0=max(0,on[0]-int(.03*sr));z0=min(len(x),on[-1]+int(.18*sr));KEEP=.36
    d=np.flatnonzero(np.diff(np.r_[0,q.astype(int),0]));cuts=[]
    for a,b in zip(d[::2],d[1::2]):
        if a>on[0] and b<on[-1] and (b-a)/sr>KEEP+.05:m=(a+b)//2;h=int(((b-a)/sr-KEEP)/2*sr);cuts.append((m-h,m+h))
    out=[];p=a0;k=int(.008*sr)
    for a,b in cuts+[(z0,z0)]:
        y=x[p:a].copy()
        if out:y[:k]*=np.linspace(0,1,k)
        y[-k:]*=np.linspace(1,0,k);out.append(y);p=b
    y=np.concatenate(out);k=int(.09*sr);y[-k:]*=np.linspace(1,0,k)**1.5;sf.write(f'{H}/dub2/{pid}.wav',y,sr);dur=len(y)/sr
    mp=lambda s:max(0,(min(s*sr,z0)-a0-sum(min(max(s*sr-a,0),b-a) for a,b in cuts))/sr)
    # line the script's words up with what was heard (numbers may be written differently), filling gaps evenly
    nm=lambda s:re.sub('[^a-z0-9]','',s.lower());A=[nm(v) for v in want];C=[nm(v[0]) for v in R];st=[None]*len(A);en=[None]*len(A)
    for op,i0,i1,j0,j1 in difflib.SequenceMatcher(None,A,C,autojunk=False).get_opcodes():
        n=i1-i0
        if not n:continue
        if j1>j0:s0,s1=mp(R[j0][1]),mp(R[j1-1][2])
        else:s0=mp(R[j0-1][2]) if j0 else 0;s1=mp(R[j0][1]) if j0<len(R) else dur
        for i in range(n):
            if op=='equal':st[i0+i],en[i0+i]=mp(R[j0+i][1]),mp(R[j0+i][2])
            else:st[i0+i],en[i0+i]=s0+(s1-s0)*i/n,s0+(s1-s0)*(i+1)/n
    seg.append(dict(p=pid,s=0,e=dur,at=round(t,3)));L.append(dict(id=pid,a=round(t,3),b=round(t+dur-.1,3),w=[round(t+v,3) for v in st],e=[round(t+v,3) for v in en],t=want));t+=dur-.1+GAP[pid]
json.dump(dict(dur=round(t,2),seg=seg,lines=L),open(H+'/timeline.json','w'));print('length',round(t,2),'real voices',len(seg));print(' '.join(f"{l['id']}:{l['a']:.1f}-{l['b']:.1f}" for l in L))
