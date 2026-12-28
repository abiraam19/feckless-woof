"""a stand-in timeline from word lengths, only for building the pictures while the voice records"""
import json,script as M
L=[];t=.12
for pid,_,_,ls in M.PASS:
    ws=ls[0][1].split();w=[];e=[];a=t
    for x in ws:
        d=.12+.045*len(x);w.append(round(t,3));e.append(round(t+d,3));t+=d+(.62 if x[-1] in '.!?' else .2 if x[-1]==',' else 0)
    L.append(dict(id=ls[0][0],text=' '.join(ws),a=a,b=e[-1],w=w,e=e,t=ws));t+=.4
O=dict(dur=round(t+4,2),seg=[],lines=L);open('timeline.js','w').write('const TL='+json.dumps(O));print(O['dur'])
