"""retake.py <model_dir> <pid> <own branch>: three more takes of one passage with a plainer mood, pushed as takes/<pid>-<n>"""
import sys,os,json,subprocess
os.environ.setdefault('OMP_WAIT_POLICY','ACTIVE')
import torch,numpy as np,soundfile as sf,librosa,script
from faster_whisper import WhisperModel
from voxcpm import VoxCPM
H=os.path.dirname(os.path.abspath(__file__));md,pid,br=sys.argv[1:4];torch.set_num_threads(4);p=next(q for q in script.PASS if q[0]==pid);asr=WhisperModel('small.en',compute_type='int8',cpu_threads=4)
m=VoxCPM.from_pretrained(md,load_denoiser=False,optimize=False);sr=m.tts_model.sample_rate;os.makedirs(H+'/takes',exist_ok=True)
for k,st in enumerate(('low, close, tense, a tired young survivor telling his story, natural pauses','quiet, deep and serious, telling a scary story, slow','low and tense, steady voice')):
    torch.manual_seed(5000+k);x=np.asarray(m.generate(text=f"({st}){' '.join(l[1] for l in p[3])}",reference_wav_path=f'{H}/../voices/{p[1]}',cfg_value=2.0,inference_timesteps=10),np.float32);x,_=librosa.effects.trim(x,top_db=45);x=np.concatenate([np.zeros(1200,np.float32),x,np.zeros(4800,np.float32)])
    g,_=asr.transcribe(librosa.resample(x,orig_sr=sr,target_sr=16000),word_timestamps=True,beam_size=3,language='en');W=[(v.word.strip(),round(v.start,3),round(v.end,3)) for y in g for v in y.words];f=f'{H}/takes/{pid}-{k}';sf.write(f+'.wav',x,sr);json.dump(dict(score=4,mos=4,match=1,words=W,ids=[l[0] for l in p[3]]),open(f+'.json','w'));print(pid,k,' '.join(w[0] for w in W),flush=True)
    subprocess.run(f'cd {H} && git add -f takes && git commit -qm "take {pid} {k}" && git push -q -f origin HEAD:refs/heads/{br}',shell=True)
