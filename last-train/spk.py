"""How much does a clip sound like the chosen voice? prints similarity (0..1) and pitch. usage: spk.py [files]"""
import sys,glob,os,numpy as np,soundfile as sf,librosa,torch
from transformers import Wav2Vec2FeatureExtractor,WavLMForXVector
torch.set_num_threads(4);n='microsoft/wavlm-base-plus-sv';F=Wav2Vec2FeatureExtractor.from_pretrained(n);M=WavLMForXVector.from_pretrained(n).eval()
def load(f):x,sr=sf.read(f,dtype='float32');return librosa.resample(x,orig_sr=sr,target_sr=16000)
def emb(y):
    with torch.no_grad():return torch.nn.functional.normalize(M(**F(y,sampling_rate=16000,return_tensors='pt')).embeddings,dim=-1)[0]
def pitch(y):f=librosa.yin(y,fmin=60,fmax=450,sr=16000,frame_length=2048,hop_length=512);r=librosa.feature.rms(y=y,frame_length=2048,hop_length=512)[0][:len(f)];f=f[:len(r)][r>r.max()*.25];return float(np.median(f))
if __name__=='__main__':
    H=os.path.dirname(os.path.abspath(__file__));R={k:emb(load(f'{H}/../voices/{v}')) for k,v in(('P','2-true-crime-host.wav'),('J','5-thriller-narrator.wav'))}
    for k,v in(('P','2-true-crime-host.wav'),('J','5-thriller-narrator.wav')):print('reference',k,'pitch',round(pitch(load(f'{H}/../voices/{v}'))))
    for f in sys.argv[1:] or sorted(glob.glob(H+'/dub/*.wav')):y=load(f);b=os.path.basename(f);e=emb(y);print(b,'like Sam',round(float(e@R['P']),2),'like June',round(float(e@R['J']),2),'pitch',round(pitch(y)))
