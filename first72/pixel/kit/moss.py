# python gen.py jobs.json : [{"n":name,"p":prompt,"s":seconds,"seed":1,"steps":40}] -> sfx/name.wav
import os,sys,json,time;os.environ['TORCHDYNAMO_DISABLE']='1';H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H+'/src')
import torch,soundfile as sf;torch.set_num_threads(4)
from moss_soundeffect_v2 import MossSoundEffectPipeline as M
t=time.time();p=M.from_pretrained(H+'/model',torch_dtype=torch.bfloat16,device='cpu');print('loaded',round(time.time()-t),flush=True);os.makedirs(H+'/sfx',exist_ok=True)
J=[j for j in json.load(open(sys.argv[1])) if not os.path.exists(f"{H}/sfx/{j['n']}.wav")]
# read every prompt first, then drop the 4 GB text reader
e=p.engine;pr=e.prompter;enc=pr.encode_prompt;K={}
with torch.no_grad(),torch.autocast('cpu',dtype=torch.bfloat16):
    K['']=enc('',positive=False,device='cpu')
    for j in J:q=f"{j['p'].strip()} duration: {round(float(j['s']),1):.1f}s";K[q]=enc(q,positive=True,device='cpu')
pr.encode_prompt=lambda q,positive=True,device=None:K[q]
pr.text_encoder=None;e.text_encoder=None;import gc,ctypes;del enc;gc.collect();ctypes.CDLL('libc.so.6').malloc_trim(0);print('text reader out, using GB',round(int(open('/proc/self/statm').read().split()[1])*4096/1e9,1),flush=True)
mem=lambda:round(int(open('/proc/self/statm').read().split()[1])*4096/1e9,1)
def trim():gc.collect();ctypes.CDLL('libc.so.6').malloc_trim(0)
for q in e.dit.parameters():q.data=q.data.to(torch.bfloat16)
trim();print('dit',next(e.dit.parameters()).dtype,'GB',mem(),flush=True)
# stage 1: only the compact form of every sound; stage 2: drop the painter, then turn each one into audio
real=e.vae.decode;Z=[]
class R:pass
def grab(z,*a,**k):Z.append(z.detach().clone());return torch.zeros(1,1,48000*30)
e.vae.decode=grab
for j in J:t=time.time();p(prompt=j['p'],seconds=j['s'],num_inference_steps=j.get('steps',36),cfg_scale=j.get('cfg',4.0),seed=j.get('seed',1),max_inference_seconds=max(5,int(j['s']+.99)));print('made',j['n'],round(time.time()-t),'s',flush=True)
e.dit=None;trim();print('GB before audio',mem(),flush=True)
for j,z in zip(J,Z):
    with torch.no_grad(),torch.autocast('cpu',dtype=torch.bfloat16):a=real(z)
    a=getattr(a,'sample',a);sf.write(f"{H}/sfx/{j['n']}.wav",a[0].float().cpu().numpy().T[:int(j['s']*48000)],48000);del a;trim();print('saved',j['n'],mem(),flush=True)
print('DONE')
