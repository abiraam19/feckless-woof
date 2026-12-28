# designs Pip's voice from a description, three tries, keeps the most natural one with a child's pitch
import sys,os,json;os.environ.setdefault('OMP_WAIT_POLICY','PASSIVE')
import torch,numpy as np,soundfile as sf,librosa,onnxruntime as ort
from faster_whisper import WhisperModel
from voxcpm import VoxCPM
torch.set_num_threads(4);S=ort.InferenceSession(sys.argv[2]);asr=WhisperModel('small.en',compute_type='int8');m=VoxCPM.from_pretrained(sys.argv[1],load_denoiser=False,optimize=False);sr=m.tts_model.sample_rate;H=os.path.dirname(os.path.abspath(__file__));best=None
t="My name is Pip. I am not scared of the snow, and I'm not scared of the cold. I'm only a little bit scared of the dark."
for k in range(3):
    torch.manual_seed(70+k);x=np.asarray(m.generate(text='(a seven year old American boy, small, high, soft and clear child voice, serious, a little shy, natural speaking, quiet room)'+t,cfg_value=2.2,inference_timesteps=10),np.float32);x,_=librosa.effects.trim(x,top_db=45);y=librosa.resample(x,orig_sr=sr,target_sr=16000);f,_,_=librosa.pyin(y,fmin=80,fmax=600,sr=16000);p=float(np.nanmedian(f));z=y/np.sqrt((y[np.abs(y)>.01]**2).mean())*.08;q=float(S.run(None,{'wave':np.clip(z,-1,1)[None].astype(np.float32)})[0][0]);tx=' '.join(s.text for s in asr.transcribe(y,language='en')[0]);print(k,'pitch',round(p),'natural',round(q,2),round(len(x)/sr,1),'s |',tx,flush=True);g=q-abs(p-285)/90;sf.write(f'{H}/out/pip{k}.wav',x,sr)
    if best is None or g>best[0]:best=(g,x,k)
sf.write(f'{H}/../../voices/pip.wav',best[1],sr);print('KEPT',best[2])
