"""designs Eli's voice from a description, keeps the best of three takes as the line in the film and as his reference clip"""
import os,sys,json,time;os.environ['HF_HUB_DISABLE_XET']='1'
S='/tmp/claude-0/s/114017275567/scratchpad';sys.path.insert(0,S);H=os.path.dirname(os.path.abspath(__file__))
import torch,numpy as np,soundfile as sf,librosa;torch.set_num_threads(4)
from voxcpm import VoxCPM
from faster_whisper import WhisperModel
os.chdir(S);from mos2 import sc
m=VoxCPM.from_pretrained('hf/vox',load_denoiser=False,optimize=False);sr=m.tts_model.sample_rate;asr=WhisperModel('small.en',compute_type='int8',cpu_threads=4)
P="Mara, I'm across the river. The bridge is jammed, so I'm going to walk to you. Whatever you do, don't make a sound."
V="young American man in his early twenties, clear warm male voice, a little out of breath, scared but trying to stay calm, talking quietly into a phone"
B=None
for s in (27,58,71,90):
    torch.manual_seed(s);t=time.time();x=np.asarray(m.generate(text=f'({V}){P}',cfg_value=2.0,inference_timesteps=10),np.float32);x,_=librosa.effects.trim(x,top_db=45);x=np.concatenate([np.zeros(1200,np.float32),x,np.zeros(4800,np.float32)]);f=f'{H}/out/eli_{s}.wav';sf.write(f,x,sr)
    y=librosa.resample(x,orig_sr=sr,target_sr=16000);sg,_=asr.transcribe(y,word_timestamps=True,beam_size=3,language='en');W=[(v.word.strip(),round(v.start,3),round(v.end,3)) for q in sg for v in q.words];q=sc(f);T=' '.join(w[0] for w in W);ok=all(k in T.lower() for k in('mara','river','jammed','walk','whatever',"don't"))
    print(s,f'{len(x)/sr:.1f}s took {time.time()-t:.0f}s natural {q:.2f} pitch {np.median(librosa.yin(y,fmin=60,fmax=350,sr=16000)):.0f} all words {ok} |',T,flush=True)
    if B is None or q+3*ok>B[0]:B=(q+3*ok,s,x,W,q)
_,s,x,W,q=B;sf.write(f'{H}/../../../voices/eli-young-brother.wav',x,sr);i=[k for k,w in enumerate(W) if w[0].lower().startswith('don')][-1];W=W[:i+1];n=int((W[i][2]+.02)*sr);x=x[:n].copy();x[-120:]*=np.linspace(1,0,120);x=np.concatenate([x,np.zeros(1200,np.float32)]);sf.write(f'{H}/dub/e1.wav',x,sr);json.dump(dict(score=q,mos=q,match=1,words=W,ids=['m']),open(f'{H}/dub/e1.json','w'));print('ELI',s,flush=True)
