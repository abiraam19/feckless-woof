"""Places every recorded sentence where the pictures expect it: small tempo change only, pitch kept."""
import json,subprocess,os,numpy as np,soundfile as sf
H=os.path.dirname(os.path.abspath(__file__));A=json.load(open(H+'/timeline.json'));B=json.load(open(H+'/timeline_render.json'));S=[];CP=[];G={x['p']:x for x in A['seg']}
for a,b in zip(A['lines'],B['lines']):
    x,sr=sf.read(f"{H}/dub2/{a['id']}.wav");at=G[a['id']]['at'];T=a['t'];cut=[i+1 for i,q in enumerate(T[:-1]) if q[-1]=='.' or q[-1]==',' and a['id'] in('brace','damper','wind')]+[len(T)];i0=0;W=[];E=[];floor=0
    for n,i1 in enumerate(cut):
        p=(a['w'][i0]+a['e'][i0-1])/2 if i0 else at;q=(a['w'][i1]+a['e'][i1-1])/2 if i1<len(T) else at+len(x)/sr
        real=a['e'][i1-1]-a['w'][i0];want=b['e'][i1-1]-b['w'][i0];r=max(.92,min(1.10,real/want));y=x[int((p-at)*sr):int((q-at)*sr)].copy();k=int(.006*sr);y[:k]*=np.linspace(0,1,k);y[-k:]*=np.linspace(1,0,k);nm=f"{a['id']}_{n}";f=f'{H}/dub2/{nm}_r.wav';o=f'{H}/dub2/{nm}.wav';sf.write(f,y,sr);subprocess.run(['ffmpeg','-y','-v','error','-i',f,'-af',f'rubberband=tempo={r:.4f}',o],check=True)
        s=b['w'][i0]
        if a['id']=='end':s=b['e'][-1]+.03-real/r
        s=max(s,floor+.12);m=lambda v:round(s+(v-a['w'][i0])/r,3);S.append(dict(p=nm,s=0,e=sf.info(o).duration,at=round(m(p),3)));W+=[m(v) for v in a['w'][i0:i1]];E+=[m(v) for v in a['e'][i0:i1]];floor=E[-1];i0=i1
    CP.append(dict(id=a['id'],t=T,a=W[0],b=E[-1],w=W,e=E));print(a['id'],round(W[0],2),round(E[-1],2),'cue drift',round(max(abs(u-v) for u,v in zip(W,b['w'])),2))
B['seg']=S;json.dump(B,open(H+'/timeline_mix.json','w'));json.dump(dict(dur=B['dur'],lines=CP),open(H+'/caps.json','w'))
