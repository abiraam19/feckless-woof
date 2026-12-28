import json,script as M,re
src=open('timeline.py').read();ns={};exec(src[src.index('GAP=dict'):src.index('import difflib')],ns);t=.12;L=[]
for p,_,_,ls in M.PASS:
    T=ls[0][1].split();x=t;w=[];e=[]
    for q in T:d=.13+.045*len(q);w.append(round(x,3));e.append(round(x+d,3));x+=d+(max(.15,ns['EXTRA'].get(p,{}).get(q,ns['HOLD'][p])) if q[-1]=='.' and q is not T[-1] else .15 if q[-1]==',' else .02)
    L.append(dict(id=ls[0][0],text=ls[0][1],a=round(t,3),b=round(e[-1],3),w=w,e=e,t=T));t=e[-1]+ns['GAP'][p]
O=dict(dur=round(t,2),seg=[],lines=L);json.dump(O,open('timeline.json','w'));open('timeline.js','w').write('const TL='+json.dumps(O));print(t)
