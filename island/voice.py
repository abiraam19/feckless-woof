"""Emotional narration with Chatterbox (ONNX): voice.py <model_dir> <ref.wav> <out_dir> <worker> <workers> [ids]"""
import sys,os,re,json,numpy as np,soundfile as sf,onnxruntime as ort,time
from tokenizers import Tokenizer
from script import L
md,ref,out,w,n=sys.argv[1:4]+[int(v) for v in sys.argv[4:6]];ids=sys.argv[6].split(',') if len(sys.argv)>6 else None
o=ort.SessionOptions();o.intra_op_num_threads=2;S=lambda f:ort.InferenceSession(f'{md}/onnx/{f}.onnx',o)
tok=Tokenizer.from_file(md+'/tokenizer.json');enc=S('speech_encoder');emb=S('embed_tokens');lm=S('language_model_q4');dec=S('conditional_decoder')
a,_=sf.read(ref,dtype='float32');cond,pt,xv,pf=enc.run(None,{'audio_values':a[None]})
from faster_whisper import WhisperModel
asr=WhisperModel('base.en',compute_type='int8',cpu_threads=2)
NUM={'10000':'ten thousand','90':'ninety','8000':'eight thousand','3000':'three thousand','100':'one hundred','1200':'twelve hundred','1500':'fifteen hundred','1850':'eighteen fifty','1925':'nineteen twenty five','1985':'nineteen eighty five','bc':'b c','1':'one','2':'two','3':'three','7':'seven','14':'fourteen','21':'twenty one','30':'thirty'}
nrm=lambda s:' '.join(NUM.get(v,v) for v in re.sub(r'[^a-z0-9 ]','',re.sub(r'(\d)\s*,\s*(\d)',r'\1\2',s.lower().replace('mega city','megacity').replace('-',' '))).split()).split()
import difflib
def gen(text,ex,seed,T=.75):
    r=np.random.default_rng(seed);ii=np.array([tok.encode(text).ids],np.int64);pos=np.where(ii>=6561,0,np.arange(ii.shape[1])[None]-1)
    e=np.concatenate([cond,emb.run(None,{'input_ids':ii,'position_ids':pos,'exaggeration':np.array([ex],np.float32)})[0]],1);kv={f'past_key_values.{l}.{k}':np.zeros((1,16,0,64),np.float32) for l in range(30) for k in('key','value')};m=np.ones((1,e.shape[1]),np.int64);g=[6561]
    for i in range(260):
        q=lm.run(None,{'inputs_embeds':e,'attention_mask':m,**kv});z=q[0][0,-1].astype(np.float64);u=np.unique(g);z[u]=np.where(z[u]<0,z[u]*1.2,z[u]/1.2);p=np.exp((z-z.max())/T);p/=p.sum();p[p<.06*p.max()]=0;p/=p.sum();t=int(r.choice(len(p),p=p));g.append(t)
        if t==6562:break
        e=emb.run(None,{'input_ids':np.array([[t]],np.int64),'position_ids':np.array([[i+1]],np.int64),'exaggeration':np.array([ex],np.float32)})[0];m=np.concatenate([m,[[1]]],1).astype(np.int64);kv=dict(zip(kv,q[1:]))
    g=[t for t in g[1:] if t<6561];return dec.run(None,{'speech_tokens':np.concatenate([pt,np.array([g],np.int64)],1),'speaker_embeddings':xv,'speaker_features':pf})[0][0]
BO=float(os.environ.get('BOOST','0'));TK=int(os.environ.get('TAKES','2'))
def expr(x,sr=24000):
    """expressiveness: pitch movement (semitones) + loudness movement (dB/4)"""
    n=int(.04*sr);F=[];E=[]
    for a in range(0,len(x)-n,n//3):
        y=x[a:a+n]*np.hanning(n);e=np.sqrt((y**2).mean())
        if e<.012:continue
        c=np.fft.irfft(np.abs(np.fft.rfft(y,4*n))**2)[:n];lo,hi=sr//300,sr//60;k=lo+np.argmax(c[lo:hi]);E.append(20*np.log10(e))
        if c[k]>.55*c[0]:F.append(sr/k)
    if len(F)<8:return 0
    st=12*np.log2(np.array(F)/np.median(F));st=st[abs(st)<10];return float(st.std()+np.std(E)/4)
def hear(x,id):
    p=f'{out}/{id}.tmp{w}.wav';sf.write(p,x,24000);sg,_=asr.transcribe(p,word_timestamps=True,beam_size=2,language='en');W=[(v.word.strip(),round(v.start,2),round(v.end,2)) for y in sg for v in y.words];os.remove(p);return W
for i,(id,ex,gap,text) in enumerate([l for l in L if l[0]!='r1']):
    if i%n!=w or(ids and id not in ids):continue
    C=[];t0=time.time();old=f'{out}/{id}.wav'
    if os.path.exists(old):x,_=sf.read(old,dtype='float32');C.append((1.,expr(x),x,json.load(open(old[:-3]+'json')),'old'))
    for s in range(TK+2):
        if s>=TK and any(c[0]>.94 for c in C):break
        x=gen(text,ex+BO,900+100*s+i,.85);k=np.where(np.abs(x)>.012)[0]
        if len(k)<2000:continue
        x=x[max(0,k[0]-600):k[-1]+1800];W=hear(x,id);C.append((difflib.SequenceMatcher(None,nrm(text),nrm(' '.join(v[0] for v in W))).ratio(),expr(x),x,W,s))
    ok=[c for c in C if c[0]>.94] or [max(C,key=lambda c:c[0])];b=max(ok,key=lambda c:c[1]);sf.write(old,b[2],24000);json.dump(b[3],open(old[:-3]+'json','w'))
    print(id,'match',round(b[0],2),'expr',round(b[1],2),'from',[round(c[1],2) for c in C],'take',b[4],f'{len(b[2])/24000:.1f}s {time.time()-t0:.0f}s |',' '.join(v[0] for v in b[3]),flush=True)
