"""Builds scene.js: the Part 1 engine (../bunker/scene.js) + this part's camera and story (part2.js)."""
import re
s=open('../bunker/scene.js').read();L=s.split('\n');find=lambda p:next(l for l in L if l.startswith(p))
i0=s.index('// camera [time');i1=s.index('let cx,cy,cz,k,cs');i2=s.index('const light=');i3=s.index('function recess(');i4=s.index('function section(')
head=s[:i0]+'const WD={};TL.forEach(s=>WD[s.id]=s.w);const w0=(id,n)=>WD[id][Math.min(n,WD[id].length-1)];\n';eng=s[i1:i2]
sh=re.search(r's=q\(T\.c1.*?;shX',eng)[0]
eng=eng.replace(sh,"s=q(w0('h1',4)+.15,.45,26)+q(w0('h1',4)+.6,.35,18)+q(w0('i2',9),.4,14)+q(T.d4,.4,18)+q(w0('d4',3),.6,26)+q(w0('d4',4),.6,28)+q(E.d4+.9,.4,28)+q(w0('e2',5)+.5,.35,20)+q(w0('f1',3),.4,12)+q(T.g3+.2,.4,14)+(t>w0('d4',3)&&t<E.d4+.6?5:0);shX")
rooms=s[i3:i4]
rooms=re.sub(r'human\([^()]*\)','0',rooms)
rooms=rooms.replace("sfan(x+.65,.82,.46,t)","sfan(x+.65,.82,.46,FAN(t))").replace("*(t<T.f3||t>E.f3+3?1:lp(.3,1.25,ss(sg(t,T.f3,E.f3))))","").replace("if(!all&&(i+r*11)/33>n)continue;","").replace("const f=t<T.w1?.85:lp(.15,.9,ss(sg(t,T.w2,E.w2+.2)));","const f0=LVL(t);").replace("1.3*f+","1.3*(i==1?f0*1.1-.12:.85)+").replace("const dead=t>T.t1+.7&&t<T.t2,bt=t>T.t2;","const dead=false,bt=false;").replace("const v=t>T.t2+1.2&&t<T.x1?Math.sin(t*70)*.02:0;","const v=0;")
rooms=rooms.replace("const w=env(t,T.a1,E.a2);if(w>0)","if(0)")
wat=s[s.index('function water('):s.index('function slab(')].replace("const dead=t>T.t1+.5&&t<T.p1;","const dead=false;").replace("if(t>T.t1+.3&&t<T.t2+.3)","if(0)")
ui=find('const txt=')+'\n'+find('function pin(')+'\n'+find('function title(')+'\n'+find('const STAR=')+'\n'
rd=s[s.index('window.render=t=>{'):]
bk=rd[rd.index('g.setTransform'):rd.index(' terrain(-6,Y1,2,0,t);')];po=rd[rd.index(' for(let i=0;i<70;i++){const s=1+hs'):rd.index(' inset(t);')]
K=open('camera.js').read()
eng=eng.replace(next(l for l in eng.split('\n') if l.startswith('const Z=')),"const Z=[];for(let i=0;i<30;i++)Z.push([5.6+hs(i+21)*3.2,-4+hs(i+77)*9.8,i]);")
open('scene.js','w').write(head+K+'\n'+eng+rooms+wat+ui+'function backdrop(t){'+bk+'}\nfunction post(t){'+po+'}\n'+open('part2.js').read())
