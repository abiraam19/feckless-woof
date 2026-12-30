"""Which single dose mattered most: each dose is thrown away in turn, with every other dose going to the same person on the same day."""
import re
s=open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/../dose/sim.py').read();s=s[:s.index("if __name__")]
s=s.replace("def run(seed,rule,full=False):","def run(seed,rule,full=False,skip=None):").replace("if c is not None:st[c]=0;im[c]=1;day[c]=0","if c is not None and d==skip:c=None\n            if c is not None:st[c]=0;im[c]=1;day[c]=0")
s0=s
exec(s)
print(MF,PA,PB,GH)
for k in RU:
    H,INF,DO,ME,W=run(321,k,True);b=H[-1][1];r=[]
    for d,c in DO:
        if c is None:continue
        h=run(321,k,False,d)[0];r.append((h[-1][1]-b,d,c,ROLE[c]))
    print(k,'final',b,sorted(r)[:6],'best to skip',sorted(r)[-3:])
    # descendants in the infection tree each dose cut: infections prevented measured by total infected
for k in RU:
    H=run(321,k,True)[0];print(k,[(h[0],h[1],h[2]+h[3],h[4],h[6]) for h in H[20:]])
    s=H[-1][7];print(k,'alive',[i for i in range(100) if s[i]!='4'])
print('=== fixed')
src=s0.replace("if lab:","if True:").replace("            if c is not None and d==skip:c=None","            c=plan.get(d) if d!=skip else None\n            if c is not None and gone[c]:c=None").replace("skip=None):","skip=None,plan=None):").replace("def run(","def runf(")
exec(src)
out={}
for k in RU:
    H,INF,DO,ME,W=run(321,k,True);plan={d:c for d,c in DO if c is not None};b=H[-1][1];x=runf(321,k,False,None,plan)[0];print(k,'check',b,x[-1][1]);r=[]
    for d,c in plan.items():
        h=runf(321,k,False,d,plan)[0];tot=lambda h:h[-1][1];r.append((h[-1][1]-b,d,c,ROLE[c],h[13][1],h[19][1]))
    r.sort();out[k]=r;print(r[:10],'...',r[-4:])
# how many days before each village falls, and other seeds: people alive who never had a dose
import statistics
R=[]
for sd in range(1000):
    o=[]
    for k in RU:
        H,INF,DO,ME,W=run(sd,k,True);z=H[-1][7];al=sum(q!='4' for q in z);dn=len([1 for d,c in DO if c is not None]);o.append((al,dn,sum(1 for q in z if q not in '34')))
    R.append(o)
for i,k in enumerate(RU):print(k,'alive median',statistics.median(o[i][0] for o in R),'doses',statistics.median(o[i][1] for o in R),'alive without dose median',statistics.median(o[i][2] for o in R),'mean',statistics.mean(o[i][2] for o in R))
