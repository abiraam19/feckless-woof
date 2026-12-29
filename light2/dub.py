"""usage: dub.py <model_dir> <scorer.onnx> <fwd|rev>  records script.py into dub/ ; two machines work from opposite ends and stop when they meet"""
import sys,os,json,re,time,difflib,subprocess
os.environ.setdefault('HF_HUB_DISABLE_XET','1');os.environ.setdefault('OMP_WAIT_POLICY','PASSIVE')
import torch,numpy as np,soundfile as sf,librosa,onnxruntime as ort
from faster_whisper import WhisperModel
from voxcpm import VoxCPM
import script
HERE=os.path.dirname(os.path.abspath(__file__));torch.set_num_threads(int(os.environ.get('TH','4')));md,scorer,way=sys.argv[1:4];PUSH=os.environ.get('PUSH')
asr=WhisperModel('small.en',compute_type='int8',cpu_threads=2);S=ort.InferenceSession(scorer) if os.path.exists(scorer) else None
NUM={'15':'fifteen','30':'thirty','38':'thirty eight','365':'three hundred sixty five','23':'twenty three','58':'fifty eight','9':'nine','21':'twenty one','16':'sixteen','37':'thirty seven','41':'forty one','50':'fifty','67':'sixty seven','99':'ninety nine','94':'ninety four','105':'a hundred and five','181':'one hundred eighty one','204':'two hundred four','211':'two hundred eleven','247':'two hundred forty seven','273':'two hundred seventy three','365':'three hundred sixty five','722':'seven hundred twenty two','7':'seven','8':'eight','9':'nine','12':'twelve','13':'thirteen','200':'two hundred','40':'forty','400':'four hundred','300':'three hundred','3':'three','35':'thirty five','111':'one hundred eleven','150':'one hundred fifty','1300':'thirteen hundred','1400':'fourteen hundred','180':'one hundred eighty','72':'seventy two','96':'ninety six','999':'nine hundred ninety nine','90':'ninety','litres':'liters','366':'three hundred and sixty six','32':'thirty two','1000':'thousand','1600':'sixteen hundred','17000':'seventeen thousand','100':'hundred','2021':'twenty twenty one','344':'three hundred and forty four','107':'a hundred and seven','388':'three hundred and eighty eight','18':'eighteen','10000':'ten thousand','2025':'twenty twenty five','2800':'two thousand eight hundred','13000':'thirteen thousand','87':'eighty seven','m87':'m eighty seven','55':'fifty five','2017':'twenty seventeen','6':'six','45':'forty five','130':'a hundred and thirty','89':'eighty nine','125':'a hundred and twenty five','14':'fourteen','84':'eighty four','70000':'seventy thousand','70':'seventy','11':'eleven','10':'ten','5':'five','4':'four','2':'two','1':'one'}
NUM.update({'94':'ninety four','25':'twenty five','26':'twenty six','28':'twenty eight','95':'ninety five','98':'ninety eight','100':'one hundred','121':'one hundred twenty one','179':'one hundred seventy nine','200':'two hundred','365':'three hundred sixty five','1000':'a thousand','1st':'first','3rd':'third'})
def nrm(s):
    s=re.sub(r'(\d),(\d)',r'\1\2',s).replace('%',' percent')
    return ' '.join(NUM.get(v,v) for v in re.sub(r'[^a-z0-9 ]','',s.lower().replace('-',' ')).split()).split()
def mos(x,sr):
    if S is None:return 4.
    y=librosa.resample(x,orig_sr=sr,target_sr=16000);y=y/np.sqrt((y[np.abs(y)>.01]**2).mean())*.08;return float(S.run(None,{'wave':np.clip(y,-1,1)[None].astype(np.float32)})[0][0])
m=VoxCPM.from_pretrained(md,load_denoiser=False,optimize=False);sr=m.tts_model.sample_rate;out=f'{HERE}/dub';os.makedirs(out,exist_ok=True);print('ready',flush=True)
P=list(enumerate(script.PASS))
if way=='rev':P=P[::-1]
if way not in('fwd','rev'):P=[p for w in way.split(',') for p in P if p[1][0]==w]
for n,(pid,ref,style,L) in P:
    if os.path.exists(f'{out}/{pid}.json') or (way=='rev' and os.path.exists(f'{HERE}/farm/STOP')):continue
    text=' '.join(l[1] for l in L);want=nrm(text);best=None
    for a_,b_ in script.SAY.items():text=text.replace(a_,b_)
    for k in range(2):
        if best and best[2]['match']>.8:break
        torch.manual_seed(1000+n*10+k);t0=time.time();x=np.asarray(m.generate(text=f'({style}){text}',reference_wav_path=f'{HERE}/../voices/{ref}',cfg_value=2.0,inference_timesteps=10),np.float32)
        x,_=librosa.effects.trim(x,top_db=45,frame_length=2048,hop_length=512);x=np.concatenate([np.zeros(1200,np.float32),x,np.zeros(4800,np.float32)])
        sg,_=asr.transcribe(librosa.resample(x,orig_sr=sr,target_sr=16000),word_timestamps=True,beam_size=3,language='en');W=[(v.word.strip(),round(v.start,3),round(v.end,3)) for y in sg for v in y.words]
        r=difflib.SequenceMatcher(None,want,nrm(' '.join(v[0] for v in W)),autojunk=False).ratio();q=mos(x,sr);score=q-(0 if r>.95 else 8*(1-r)+.3)
        print(pid,'take',k,f'{len(x)/sr:.1f}s in {time.time()-t0:.0f}s match {r:.2f} natural {q:.2f} |',' '.join(v[0] for v in W),flush=True)
        if best is None or score>best[0]:best=(score,x,dict(score=score,mos=q,match=r,words=W,ids=[l[0] for l in L]))
    if os.path.exists(f'{out}/{pid}.json'):continue
    sf.write(f'{out}/{pid}.wav',best[1],sr);json.dump(best[2],open(f'{out}/{pid}.json','w'))
    if PUSH:subprocess.run(f'cd {HERE} && git add -f dub/{pid}.wav dub/{pid}.json && git commit -qm "voice {pid}" && git push -q origin HEAD:{PUSH}',shell=True)
print('DONE',flush=True)
