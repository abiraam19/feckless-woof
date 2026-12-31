"""Times the film from the recorded words. Before the recordings exist it uses an estimate, so the picture can be built."""
import json,os,re,script as M
H=os.path.dirname(os.path.abspath(__file__));GAP={};GP=lambda p:dict(end=3.0,open=.45,bolt=.55,dark=.6,gate=.6,dinos=.6,gap=.5,beach=.5,boom=.9,herd=.6,run=.5,let=.8,sleep=.8,scratch=.7,lamp=.6,time=.8,turn=.8,count=.8).get(p[3:],.42);BRK=.08;PIN=dict(e1_open=8.95,e2_open=9.3,e2_run=71.4,e3_open=4.6);BK=lambda p:{'e1_open':.62,'e2_open':.30,'e3_open':.25}.get(p,.08);t=.35;L=[];seg=[]
if any(os.path.exists(f'{H}/dub/{p[0]}.json') for p in M.PASS):
    import numpy as np,soundfile as sf
    from scipy.ndimage import uniform_filter1d as uf
    os.makedirs(H+'/dub2',exist_ok=True);import difflib
for pid,_,_,ls in M.PASS:
    want=ls[0][1].split();f=f'{H}/dub/{pid}.json'
    if not os.path.exists(f):
        x=t;w=[];e=[]
        for q in want:w.append(round(x,3));d=.17+.042*len(q);x+=d;e.append(round(x-.03,3));x+=.28 if q[-1] in '.?' else .12 if q[-1]==',' else 0
        L.append(dict(id=pid,a=t,b=e[-1],w=w,e=e,t=want));t=e[-1]+GP(pid);t=PIN.get(pid,t);continue
    x,sr=sf.read(f'{H}/dub/{pid}.wav');R=[list(q) for q in json.load(open(f))['words']]
    e=np.sqrt(uf(x**2,int(.02*sr)).clip(0));q=e<np.percentile(e,95)*.04;on=np.flatnonzero(~q);a0=max(0,on[0]-int(.03*sr));z0=min(len(x),on[-1]+int(.18*sr));KEEP=.22
    d=np.flatnonzero(np.diff(np.r_[0,q.astype(int),0]));cuts=[]
    for a,b in zip(d[::2],d[1::2]):
        if a>on[0] and b<on[-1] and (b-a)/sr>KEEP+.05:m=(a+b)//2;h=int(((b-a)/sr-KEEP)/2*sr);cuts.append((m-h,m+h))
    out=[];p=a0;k=int(.008*sr)
    for a,b in cuts+[(z0,z0)]:
        y=x[p:a].copy()
        if out:y[:k]*=np.linspace(0,1,k)
        y[-k:]*=np.linspace(1,0,k);out.append(y);p=b
    y=np.concatenate(out);k=int(.09*sr);y[-k:]*=np.linspace(1,0,k)**1.5;sf.write(f'{H}/dub2/{pid}.wav',y,sr);dur=len(y)/sr
    k0=int(.012*sr);mp=lambda s:max(0,(min(s*sr,z0)-a0-sum(min(max(s*sr-a,0),b-a) for a,b in cuts))/sr)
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
    for i in range(1,len(st)):       # a heard number can come back squeezed: share the time out by word length
        if en[i]-st[i]<.06:
            lo=i
            while lo>0 and en[lo-1]-st[lo-1]<.06:lo-=1
            hi=i
            while hi+1<len(st) and en[hi+1]-st[hi+1]<.06:hi+=1
            A_=en[lo-1] if lo else 0;Z_=st[hi+1] if hi+1<len(st) else dur;n=[len(want[q])+1 for q in range(lo,hi+1)];x_=A_+.05
            for q in range(lo,hi+1):d_=(Z_-A_-.05)*n[q-lo]/sum(n);st[q]=x_;en[q]=x_+d_-.02;x_+=d_
    # breathing room after each sentence, cut in at the quietest point between the words
    out=[];p=0;add=0;ns=list(st);ne=list(en);ee=np.sqrt(uf(y**2,int(.03*sr)).clip(0))
    for i in range(len(st)):
        ns[i]+=add;ne[i]+=add
        if want[i][-1] in '.?' and i+1<len(st):
            u=int(max(0,en[i]-.05)*sr);v=int(min(dur,st[i+1]+.12)*sr);c=u+int(ee[u:max(v,u+1)].argmin());z=y[p:c].copy();z[-k0:]*=np.linspace(1,0,k0)
            if out:z[:k0]*=np.linspace(0,1,k0)
            out+=[z,np.zeros(int(BK(pid)*sr))];p=c;add+=BK(pid)
    z=y[p:].copy()
    if out:z[:k0]*=np.linspace(0,1,k0)
    y=np.concatenate(out+[z]);st,en=ns,ne;dur=len(y)/sr;sf.write(f'{H}/dub2/{pid}.wav',y,sr)
    seg.append(dict(p=pid,s=0,e=dur,at=round(t,3)));L.append(dict(id=pid,a=round(t,3),b=round(t+dur-.1,3),w=[round(t+v,3) for v in st],e=[round(t+v,3) for v in en],t=want));t+=dur-.1+GP(pid);t=PIN.get(pid,t)
json.dump(dict(dur=round(round(t*30)/30,6),seg=seg,lines=L,bpm=round(t*117/60/16)*16*60/(round(t*30)/30)),open(H+f'/t{M.EP}.json','w'));print('length',round(t,2),'real voices',len(seg));print(' '.join(f"{l['id']}:{l['a']:.1f}-{l['b']:.1f}" for l in L))
