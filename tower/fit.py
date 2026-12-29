"""Places the recorded lines in the slots the pictures were rendered to: small tempo change only, pitch kept."""
import json,subprocess,os,soundfile as sf
H=os.path.dirname(os.path.abspath(__file__));A=json.load(open(H+'/timeline.json'));B=json.load(open(H+'/timeline_render.json'));S=[];CP=[]
G={x['p']:x for x in A['seg']}
for i,(a,b) in enumerate(zip(A['lines'],B['lines'])):
    s=G[a['id']];real=a['b']-a['a'];want=b['b']-b['a'];nx=B['lines'][i+1]['a'] if i+1<len(B['lines']) else B['dur']+.45
    r=max(.90,min(1.12,real/want));f=f"{H}/dub2/{a['id']}.wav";o=f"{H}/dub2/{a['id']}_fit.wav";subprocess.run(['ffmpeg','-y','-v','error','-i',f,'-af',f'rubberband=tempo={r:.4f}',o],check=True) if abs(r-1)>.01 else subprocess.run(['cp',f,o]);d=sf.info(o).duration
    at=b['a']-(s['at']-a['a'])/r
    S.append(dict(p=a['id']+'_fit',s=0,e=d,at=round(at,3)));m=lambda v:round(b['a']+(v-a['a'])/r,3);CP.append(dict(id=a['id'],t=a['t'],a=b['a'],b=m(a['b']),w=[m(v) for v in a['w']],e=[m(v) for v in a['e']]))
    print(a['id'],'real',round(real,2),'slot',round(want,2),'tempo',round(r,3),'gap after',round(nx-m(a['b']),2),'cue drift',round(max(abs(x-y) for x,y in zip(CP[-1]['w'],b['w'])),2))
B['seg']=S;json.dump(B,open(H+'/timeline_mix.json','w'));json.dump(dict(dur=B['dur'],lines=CP),open(H+'/caps.json','w'))
