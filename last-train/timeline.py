"""Recorded passages (dub/) -> timeline.json with a start time for every word. Passages not recorded yet get a guess, so work can start early."""
import json,re,difflib,os
import numpy as np
import script as M
H=os.path.dirname(os.path.abspath(__file__));N={'79':'seventy nine','140':'a hundred and forty','200':'two hundred','100':'hundred','12':'twelve','19':'nineteen','11':'eleven','6':'six','7':'seven','3':'three','4':'four','40':'forty','1':'one'}
cl=lambda v:re.sub('[^a-z0-9 ]','',v.lower().replace('-',' ')).strip();t=M.START;o=[];seg=[];mock=[]
for pid,_,_,L in M.PASS:
    TX=dict(L);ids=[l[0] for l in L];ws=[(i,v) for i in ids for v in TX[i].split()];f=f'{H}/dub/{pid}';x=None
    if not (os.path.exists(f+'.json') and os.path.exists(f+'.wav')):
        mock.append(pid);p=.05;W=[]
        for i,v in ws:W.append((p,p+.27));p+=.32+.34*(v[-1] in '.?!')+.12*(v[-1]==',')
        end=p
    else:
        import soundfile as sf
        J=json.load(open(f+'.json'));hh=[]
        for v,a,b in J['words']:
            p=' '.join(N.get(q,q) for q in cl(v).split()).split();hh+=[(z,a+(b-a)*i/len(p),a+(b-a)*(i+1)/len(p)) for i,z in enumerate(p)]
        Q=[(z,n) for n,(_,v) in enumerate(ws) for z in cl(v).split()];S={};E={}
        for m in difflib.SequenceMatcher(None,[z for z,_ in Q],[h[0] for h in hh],autojunk=False).get_matching_blocks():
            for j in range(m.size):n=Q[m.a+j][1];S.setdefault(n,hh[m.b+j][1]);E[n]=hh[m.b+j][2]
        S.setdefault(0,hh[0][1]);ks=sorted(S)+[len(ws)];S[len(ws)]=hh[-1][2]
        for p,q in zip(ks,ks[1:]):
            for i in range(p+1,q):S[i]=S[p]+(S[q]-S[p])*(i-p)/(q-p)
        W=[(S[n],E.get(n,S[n+1])) for n in range(len(ws))];x,sr=sf.read(f+'.wav');e=np.convolve(x**2,np.ones(int(.03*sr))/int(.03*sr),'same');end=len(x)/sr
    cut=0
    for q,i in enumerate(ids):
        k=[n for n,w in enumerate(ws) if w[0]==i];a,b=W[k[0]][0],max(W[k[-1]][1],W[k[-1]][0]+.12);last=q==len(ids)-1
        if last:c=end
        else:
            nx=W[k[-1]+1][0];c=(b+nx)/2
            if x is not None:lo,hi=int(max(b-.08,W[k[-1]][0]+.15)*sr),int((nx+.03)*sr);c=(lo+int(np.argmin(e[lo:hi])))/sr if hi>lo+10 else c
        o.append(dict(id=i,a=round(t+a-cut,3),b=round(t+b-cut,3),text=TX[i],w=[round(t+W[n][0]-cut,3) for n in k]));seg.append(dict(p=pid,s=round(cut,4),e=round(c,4),at=round(t,4)));g=M.GAP.get(i,0);t+=(b-cut+g) if last else (c-cut+g);cut=c
json.dump(dict(dur=round(t,2),seg=seg,lines=o),open(H+'/timeline.json','w'));print('dur',round(t,1),'speech',round(sum(l['b']-l['a'] for l in o),1),'not recorded yet:',mock)
