# shots and lines -> times. numbers are silences (s), names are lines. est. length until a line is recorded
import json,os,script
L={l[0]:l[1] for p in script.PASS for l in p[3]};H=os.path.dirname(os.path.abspath(__file__))
def dur(i):
    p=f'{H}/dub/{i}.json'
    if os.path.exists(p):w=json.load(open(p))['words'];return w[-1][2]+.12
    return .45*len(L[i].split())+.3
def fixw(W):
    r=[]
    for w,a,b in W:
        if w[:4] in('1214','1212') or w=='greenhouse':m=round((a+b)/2,3);r+=[[w,a,m],['-',m,b]]
        else:r.append([w,a,b])
    return r
S=[('open',[.45,'n1',.35]),('bed',[.5,'p1',.45]),('faces',[.1,'d1',.45]),('count',[4.6]),('pass',[.2,'n2',.5]),
('day',[.5,'n3',.4]),('friday',[.15,'p3',.3,'d2',.35,'p4',.35]),('road',[.2,'n4',1.0]),
('table',[.5,'p5',.45,'d3',.7,'p6',.9]),('lampout',[.2,'n5',.7]),
('awake',[1.0,'p7',.5,'d4',.9]),('awake2',[.1,'n6',.8]),
('gold',[.5,'n7',.3]),('ceiling',[1.3]),('doorway',[.2,'p8',.9,'d5',.3]),
('run',[.15,'n8',.35]),('crawl',[.2,'n9',.35]),('under',[2.5]),('watch',[3.3]),('stop',[.35,'n10','=2.8']),('hand',[2.8]),('house',[4.0]),('feet',[2.4]),('bend',[2.3]),('roof',[1.5]),('light',[4.7]),('leave',[4.0]),
('dawn',[1.2,'p9',.6,'d6',.8]),('move',[.2,'n11',.7]),
('new',[.4,'n12',.5]),('fold',[1.6,'n13',.5]),('ask',[.2,'p10',.5]),('eye',[2.6]),('title',[3.4])]
t=0;SH=[];VO=[]
for n,I in S:
    a=t
    for x in I:
        if isinstance(x,str) and x[0]=='=':
            t=max(t,a+float(x[1:]));continue
        if isinstance(x,str):d=dur(x);VO.append(dict(id=x,t=round(t,3),d=round(d,3),text=L[x],w=fixw(json.load(open(f'{H}/dub/{x}.json'))['words']),who='pip' if x[0]=='p' else 'nell'));t+=d
        else:t+=x
    t=round(t*30)/30;SH.append([n,round(a,4),round(t,4)])
json.dump(dict(SH=SH,VO=VO,D=round(t,3)),open(H+'/timeline.json','w'));print(round(t,1),'s');print(' '.join(f'{n}:{a:.1f}' for n,a,b in SH))
