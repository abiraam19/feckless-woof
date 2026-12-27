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
NUM={'1':'one','2':'two','3':'three','7':'seven','14':'fourteen','21':'twenty one','30':'thirty'}
nrm=lambda s:' '.join(NUM.get(v,v) for v in re.sub(r'[^a-z0-9 ]','',s.lower().replace('-',' ')).split()).split()
import difflib
def gen(text,ex,seed,T=.75):
    r=np.random.default_rng(seed);ii=np.array([tok.encode(text).ids],np.int64);pos=np.where(ii>=6561,0,np.arange(ii.shape[1])[None]-1)
    e=np.concatenate([cond,emb.run(None,{'input_ids':ii,'position_ids':pos,'exaggeration':np.array([ex],np.float32)})[0]],1);kv={f'past_key_values.{l}.{k}':np.zeros((1,16,0,64),np.float32) for l in range(30) for k in('key','value')};m=np.ones((1,e.shape[1]),np.int64);g=[6561]
    for i in range(260):
        q=lm.run(None,{'inputs_embeds':e,'attention_mask':m,**kv});z=q[0][0,-1].astype(np.float64);u=np.unique(g);z[u]=np.where(z[u]<0,z[u]*1.2,z[u]/1.2);p=np.exp((z-z.max())/T);p/=p.sum();p[p<.06*p.max()]=0;p/=p.sum();t=int(r.choice(len(p),p=p));g.append(t)
        if t==6562:break
        e=emb.run(None,{'input_ids':np.array([[t]],np.int64),'position_ids':np.array([[i+1]],np.int64),'exaggeration':np.array([ex],np.float32)})[0];m=np.concatenate([m,[[1]]],1).astype(np.int64);kv=dict(zip(kv,q[1:]))
    g=[t for t in g[1:] if t<6561];return dec.run(None,{'speech_tokens':np.concatenate([pt,np.array([g],np.int64)],1),'speaker_embeddings':xv,'speaker_features':pf})[0][0]
for i,(id,ex,gap,text) in enumerate([l for l in L if l[0]!='r1']):
    if i%n!=w or(ids and id not in ids):continue
    best=None;t0=time.time()
    for s in range(4):
        x=gen(text,ex,100*s+i);k=np.where(np.abs(x)>.012)[0]
        if len(k)<2000:continue
        x=x[max(0,k[0]-600):k[-1]+1800];sf.write(f'{out}/{id}.tmp{w}.wav',x,24000);sg,_=asr.transcribe(f'{out}/{id}.tmp{w}.wav',word_timestamps=True,beam_size=2,language='en');W=[(v.word.strip(),round(v.start,2),round(v.end,2)) for y in sg for v in y.words]
        sc=difflib.SequenceMatcher(None,nrm(text),nrm(' '.join(v[0] for v in W))).ratio();d=len(x)/24000
        if best is None or sc>best[0]+.02:best=(sc,x,W,d)
        if sc>.97:break
    os.remove(f'{out}/{id}.tmp{w}.wav');sf.write(f'{out}/{id}.wav',best[1],24000);json.dump(best[2],open(f'{out}/{id}.json','w'));print(id,round(best[0],2),f'{best[3]:.2f}s wps {len(text.split())/best[3]:.2f} took {time.time()-t0:.0f}s |',' '.join(v[0] for v in best[2]),flush=True)
