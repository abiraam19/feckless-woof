"""Narration for both films, one model load: records whole passages (not single lines) in one designed narrator voice, 2+ takes, keeps the best.
usage: dub.py <model_dir> <scorer.onnx> <takes> <film>[:P1,P2] ...   (records into <film>/$OUT, default dub)"""
import sys,os,json,re,time,difflib
os.environ.setdefault('HF_HUB_DISABLE_XET','1');os.environ.setdefault('OMP_WAIT_POLICY','PASSIVE');os.environ.setdefault('KMP_BLOCKTIME','0')
import importlib.util
import torch,numpy as np,soundfile as sf,librosa,onnxruntime as ort
from faster_whisper import WhisperModel
from voxcpm import VoxCPM
HERE=os.path.dirname(os.path.abspath(__file__))
torch.set_num_threads(4);md,scorer,takes=sys.argv[1:4];takes=int(takes)
asr=WhisperModel('small.en',compute_type='int8',cpu_threads=2);q=ort.SessionOptions();q.intra_op_num_threads=2;q.add_session_config_entry('session.intra_op.allow_spinning','0');S=ort.InferenceSession(scorer,q)
NUM={'307':'three oh seven','99':'ninety nine','100':'one hundred','101':'one hundred and one','30':'thirty','60':'sixty','90':'ninety','40':'forty','9':'nine','1':'one','2':'two','3':'three','4':'four','5':'five'}
def nrm(s):return ' '.join(NUM.get(v,v) for v in re.sub(r'[^a-z0-9 ]','',re.sub(r'(\d)\s*,\s*(\d)',r'\1\2',s.lower().replace('-',' ').replace('street light','streetlight').replace('3:07','307').replace('3.07','307'))).split()).split()
def mos(x,sr):
    y=librosa.resample(x,orig_sr=sr,target_sr=16000);y=y/np.sqrt((y[np.abs(y)>.01]**2).mean())*.08;return float(S.run(None,{'wave':np.clip(y,-1,1)[None].astype(np.float32)})[0][0])
m=VoxCPM.from_pretrained(md,load_denoiser=False,optimize=False);sr=m.tts_model.sample_rate
for job in sys.argv[4:]:
  film,_,only=job.partition(':');only=only.split(',') if only else None
  sp=importlib.util.spec_from_file_location('script_'+film.replace('-','_'),f'{HERE}/{film}/script.py');F=importlib.util.module_from_spec(sp);sp.loader.exec_module(F)
  T=dict(F.L);ref=f'{HERE}/../voices/{F.VOICE}';out=f"{HERE}/{film}/{os.environ.get('OUT','dub')}";os.makedirs(out,exist_ok=True)
  for n,(pid,ids,style) in enumerate(F.PASS):
      if only and pid not in only:continue
      text=' '.join(T[i] for i in ids);want=nrm(' '.join(T[i] for i in ids));best=None
      if os.path.exists(f'{out}/{pid}.json'):b=json.load(open(f'{out}/{pid}.json'));best=(b['score'],)
      for k in range(takes+2):
          if best and (best[0]>float(os.environ.get('GOOD','4.0')) or (k>=takes and best[0]>0)):break
          torch.manual_seed(1000+n*10+k+int(os.environ.get('SEED','0')));t0=time.time()
          if pid[0]=='V':x=m.generate(text=f'({style}){text}',cfg_value=2.0,inference_timesteps=10)
          else:x=m.generate(text=f'({style}){text}',reference_wav_path=ref,cfg_value=2.0,inference_timesteps=10)
          x=np.asarray(x,np.float32);x,_=librosa.effects.trim(x,top_db=45,frame_length=2048,hop_length=512);x=np.concatenate([np.zeros(1200,np.float32),x,np.zeros(4800,np.float32)])
          sg,_=asr.transcribe(librosa.resample(x,orig_sr=sr,target_sr=16000),word_timestamps=True,beam_size=3,language='en');W=[(v.word.strip(),round(v.start,3),round(v.end,3)) for y in sg for v in y.words]
          r=difflib.SequenceMatcher(None,want,nrm(' '.join(v[0] for v in W)),autojunk=False).ratio();q=mos(x,sr);score=q-(0 if r>.97 else 8*(1-r)+.3)
          print(film,pid,'take',k,f'{len(x)/sr:.1f}s in {time.time()-t0:.0f}s match {r:.2f} natural {q:.2f} |',' '.join(v[0] for v in W),flush=True)
          if best is None or score>best[0]:best=(score,);sf.write(f'{out}/{pid}.wav',x,sr);json.dump(dict(score=score,mos=q,match=r,words=W,ids=ids),open(f'{out}/{pid}.json','w'))
