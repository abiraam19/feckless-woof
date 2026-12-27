"""Re-dub: records whole passages (not single lines) in one designed narrator voice, 2+ takes, keeps the best.
usage: dub.py <model_dir> <ref.wav> <ref_text> <scorer.onnx> <out_dir> <takes> [passage ids]"""
import sys,os,json,re,time,difflib
os.environ.setdefault('HF_HUB_DISABLE_XET','1');os.environ.setdefault('OMP_WAIT_POLICY','PASSIVE');os.environ.setdefault('KMP_BLOCKTIME','0')
import torch,numpy as np,soundfile as sf,librosa,onnxruntime as ort
from faster_whisper import WhisperModel
from voxcpm import VoxCPM
from script import L,PASS,RADIO
torch.set_num_threads(4);md,ref,rtext,scorer,out,takes=sys.argv[1:7];takes=int(takes);only=sys.argv[7].split(',') if len(sys.argv)>7 else None
os.makedirs(out,exist_ok=True);T={l[0]:l[-1] for l in L}
asr=WhisperModel('small.en',compute_type='int8',cpu_threads=2);q=ort.SessionOptions();q.intra_op_num_threads=2;q.add_session_config_entry('session.intra_op.allow_spinning','0');S=ort.InferenceSession(scorer,q)
NUM={'10000':'ten thousand','90':'ninety','8000':'eight thousand','3000':'three thousand','100':'one hundred','1200':'twelve hundred','1500':'fifteen hundred','1850':'eighteen fifty','1925':'nineteen twenty five','1985':'nineteen eighty five','bc':'b c','1':'one','2':'two','3':'three'}
def nrm(s):return ' '.join(NUM.get(v,v) for v in re.sub(r'[^a-z0-9 ]','',re.sub(r'(\d)\s*,\s*(\d)',r'\1\2',s.lower().replace('-',' ').replace('mega city','megacity'))).split()).split()
def mos(x,sr):
    y=librosa.resample(x,orig_sr=sr,target_sr=16000);y=y/np.sqrt((y[np.abs(y)>.01]**2).mean())*.08;return float(S.run(None,{'wave':np.clip(y,-1,1)[None].astype(np.float32)})[0][0])
m=VoxCPM.from_pretrained(md,load_denoiser=False,optimize=False);sr=m.tts_model.sample_rate
for n,(pid,ids,style,text) in enumerate(PASS):
    if only and pid not in only:continue
    want=nrm(' '.join(T[i] for i in ids));best=None
    if os.path.exists(f'{out}/{pid}.json'):b=json.load(open(f'{out}/{pid}.json'));best=(b['score'],)
    for k in range(takes+2):
        if best and (best[0]>float(os.environ.get('GOOD','4.0')) or (k>=takes and best[0]>0)):break
        torch.manual_seed(1000+n*10+k+int(os.environ.get('SEED','0')));t0=time.time()
        if pid=='-':x=m.generate(text=f'({RADIO}){text}',cfg_value=2.0,inference_timesteps=10)
        else:x=m.generate(text=f'({style}){text}',reference_wav_path=ref,cfg_value=2.0,inference_timesteps=10)
        x=np.asarray(x,np.float32);x,_=librosa.effects.trim(x,top_db=45,frame_length=2048,hop_length=512);x=np.concatenate([np.zeros(1200,np.float32),x,np.zeros(4800,np.float32)])
        sg,_=asr.transcribe(librosa.resample(x,orig_sr=sr,target_sr=16000),word_timestamps=True,beam_size=3,language='en');W=[(v.word.strip(),round(v.start,3),round(v.end,3)) for y in sg for v in y.words]
        r=difflib.SequenceMatcher(None,want,nrm(' '.join(v[0] for v in W)),autojunk=False).ratio();q=mos(x,sr);score=q-(0 if r>.97 else 8*(1-r)+.3)
        print(pid,'take',k,f'{len(x)/sr:.1f}s in {time.time()-t0:.0f}s match {r:.2f} natural {q:.2f} |',' '.join(v[0] for v in W),flush=True)
        if best is None or score>best[0]:best=(score,);sf.write(f'{out}/{pid}.wav',x,sr);json.dump(dict(score=score,mos=q,match=r,words=W,ids=ids),open(f'{out}/{pid}.json','w'))
