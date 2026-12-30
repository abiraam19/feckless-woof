// One Dose a Day, Episode 2: The Spread
import{T,X,M,P,cl,io,out,mix,k,pop,lin,sm,n,A_,B_,PI,WH,RD,BL,GO,GN,CY,AM,IC,VC,NAME,DU,LN,KIT,ss_,key,yr,h1,route,bigN,ring3,PC,panel,st,DAY,dose,L,POS,TR,F,day,dayF,tod,cam,door,base,web,vial,go,SIM}from'./kit.js';
const{line,circ,dot,glow,txt,chip,tag,arrow}=KIT,D_=180/PI,R=0,B=1,G=2;
const T_=Object.fromEntries(['recap','lines','queue','wall','homes','market','chart','argue','gate','guards','storm','breach','cross','dark','left','next'].map(q=>[q,A_(q)]));
const g=(t,a,b)=>k(t,a,.35)*(1-k(t,b,.3)),at=(v,u,w)=>L(v,u,w),ck=(t,v,u,w,a,el,h,dy)=>[t,...L(v,u,w),a,el,h,dy||0],LB=M.LAB;
const gd=[n('gate','one')-.5,n('gate','one',1)-.4,n('gate','three')-.35,n('gate','eight')-.35],tC=n('cross','strange')-.2,tD=n('dark','lights');
F.DK=[[0,8],[T_.lines,8],[n('lines','eleven')-.1,11],[B_('queue')+.4,11],[T_.wall+.2,12],[T_.homes,12.02],[n('homes','fourteen'),14],[B_('homes')+.4,14],[T_.market-.3,11],[B_('argue')+.4,11],[T_.gate-.3,13],[gd[1]-.05,13.01],[gd[1],14],[gd[2]-.05,14.01],[gd[2],15],[gd[3]-.05,15.01],[gd[3],16],[B_('breach')+.5,16],[T_.cross-.1,18],[T_.cross+.6,19],[T_.dark-.2,19.02],[tD,20],[n('dark','sick')-.3,20.02],[n('dark','sick'),21],[DU+1,21]];
F.HK=[[0,20.9],[B_('recap'),21.6],[T_.lines,22],[T_.lines+.01,24*3+22],[n('lines','eleven')-.6,24*3+21.4],[B_('lines'),24*3+22],[T_.queue,24*3+22.2],[B_('queue'),24*3+22.7],[T_.wall,96+22],[B_('wall'),96+23],[T_.homes,96+23.2],[B_('homes'),96+24.4],[T_.market,120+21.6],[B_('market'),120+22.4],[T_.chart+.4,120+22.6],[B_('chart'),120+23],[T_.argue,120+23.2],[B_('argue'),120+24],[T_.gate,144+3.4],[B_('gate'),144+4.9],[T_.guards,144-2.4],[T_.guards+.01,168+21.6],[B_('guards'),168+22.4],[T_.storm,168+22.8],[B_('breach'),168+26],[T_.cross-.3,168+26.4],[T_.cross+.8,168+28],[B_('cross'),168+28.4],[T_.dark,192+20.9],[B_('dark'),192+23],[DU+1,192+25]];
F.rain=t=>.95*yr(t,T_.storm-.9,B_('breach')+.9,1)+.25*yr(t,T_.lines,T_.wall,.8);F.fog=t=>.30*yr(t,T_.gate-.6,T_.guards,1)+.22*yr(t,T_.storm,T_.cross,1)+.35*k(t,T_.left-.5,1.5)*(1-k(t,T_.next+.6,1));
F.MODE=[[['crowd',0],['night',T_.lines],['queue',T_.queue-.6],['sleep',T_.wall],['day',T_.market],['night',T_.chart],['sleep',T_.gate-.5],['night',T_.guards],['sleep',T_.storm],['night',T_.cross-.4],['sleep',T_.dark+2]],[['night',0],['sleep',T_.wall-.4],['day',T_.market-1],['night',T_.chart],['sleep',T_.gate-.5],['sleep',T_.storm],['night',T_.cross-.4],['sleep',T_.dark+2]],[['night',0],['day',T_.market-1],['night',T_.chart],['petition',T_.argue-1],['sleep',T_.gate-.5],['night',T_.cross-.4],['sleep',T_.dark+2]]];
const sickList=(v,d)=>{const o=[];for(let i=0;i<100;i++)if(st(v,i,d)==2)o.push(i);return o},SR=sickList(R,11).sort((a,b)=>(b==6)-(a==6)),SG=sickList(G,11);const inT=n('queue','goes')-.1;
const Q=(j,s=0)=>{const x=j+s;return x<1?[0,LB[1]+7.4]:[.3*Math.sin(x*1.7)+ (x>9?(x-9)*1.5:0),LB[1]+7.4+Math.min(x,9.2)*1.7]};
// everyone who leaves Red between day 13 and day 16, one by one
const LV=[];[13,14,15,16].forEach((d,q)=>{let c=0;for(let i=0;i<100;i++)if(st(R,i,d)==4&&st(R,i,d-1)!=4)LV.push([i,gd[q]-.2+(c++)*.16])});
const walk=(i,t,t0,c)=>{const u=Math.max(0,t-t0)*5,pt=[[-2.2+(c%3)*2.2,29-(c%4)*1.6],[-1.5+(c%3)*1.5,33],[-1.6+(c%3)*1.6,46],[-7+(c%5)*3.4,66],[-8+(c%5)*4,90]];let d=u;for(let q=1;q<pt.length;q++){const l=Math.hypot(pt[q][0]-pt[q-1][0],pt[q][1]-pt[q-1][1]);if(d<l||q==pt.length-1){const f=Math.min(1,d/l);return[mix(pt[q-1][0],pt[q][0],f),mix(pt[q-1][1],pt[q][1],f),Math.atan2(pt[q][1]-pt[q-1][1],pt[q][0]-pt[q-1][0]),1]}d-=l}};
F.walkers=t=>{const o=[];if(t>T_.gate&&t<T_.guards)LV.forEach(([i,t0],c)=>{if(t<t0||t>t0+16)return;const s=walk(i,t,t0,c),p=L(R,s[0],s[1]);o.push([p[0],p[1],M.hdg(R,s[2]),.8])});
 if(t>T_.homes-.2&&t<T_.market-.2)for(let j=0;j<18;j++){const t0=n('homes','eighteen')-1.7+j*.19;if(t<t0)continue;const s=walk(j,t,t0,j),p=L(B,s[0],s[1]);o.push([p[0],p[1],M.hdg(B,s[2]),.8])}if(t>n('breach','break')-.2&&t<T_.cross-.4)for(let v=0;v<3;v++)for(let j=0;j<9;j++){const u=cl((t-n('breach','break')-h1(j,v)*1.2)*3.2,0,15+3*h1(j,5)),p=L(v,(j-4)*.8*(1+u*.08),42-u);o.push([p[0],p[1],M.hdg(v,-PI/2+(j-4)*.12),u>=15?.5:1.2])}return o};
// the bitten: they fall back from the broken wall
const BT=[0,1,2].map(v=>SIM.v[['sick','guard','meet'][v]].inf.filter(x=>x[0]==16&&x[1]==-2).map(x=>x[2]));
F.actor=(v,i,t,md,s)=>{if(s==4&&!(v==G&&md=='petition'))return undefined;
 if(v==R&&SIM.role[i]=='guard'&&s==2&&t>T_.guards-.8&&t<T_.storm){const b=base(v,i,t,'night',0);return[b[0],b[1],b[2],4,7.35]}
 if(md=='queue'){const j=SR.indexOf(i);if(j>=0){const u=k(t,inT,.8);if(j==0&&t>inT+.7&&t<n('queue','seventeen')-.3)return null;if(t>n('queue','seventeen')-.1&&j>0){const z=cl((t-n('queue','seventeen')-j*.05)*.55),d=door(SIM.house[i],Math.floor(i/25)),a=Q(j-1);return z>=1?[d[0],d[1],Math.atan2(-d[1],-d[0]),4]:[mix(a[0],d[0],sm(z)),mix(a[1],d[1],sm(z)),Math.atan2(d[1]-a[1],d[0]-a[0]),1]}const p=j==0?[0,LB[1]+mix(7.4,5.4,u)]:Q(j,-u);return[p[0],p[1],-PI/2,u>.02&&u<.98?1:0]}}
 if(md=='petition'){const j=SG.indexOf(i);if(j>=0){const a=PI/2+(j-5.5)*.19,r=9.2+(j%2)*1.3;return[r*Math.cos(a),LB[1]+r*Math.sin(a),-PI/2+(j-5.5)*.1,j%3==0?3:4]}if(i==28){const u=((t-T_.argue+.6)*.2)%1;return[mix(-8,0,cl(u*1.6)),mix(6,LB[1]+5.8,cl(u*1.6)),Math.atan2(-9,8),u<.62?1:0]}}
 if(t>T_.breach-.6&&t<T_.cross-.5){const j=BT[v].indexOf(i);if(j>=0){const u=k(t,n('breach','three')+j*.12,1.2);return[-5.5+j*2.2,mix(30,21,u),PI/2,u<1?1:4]}}
};
F.gate=(v,t)=>Math.max(v==R?k(t,gd[0]-.6,.9)*(1-k(t,T_.guards-.6,.8)):0,v==B?k(t,n('homes','eighteen')-2.4,.8)*(1-k(t,T_.market-.5,.6)):0,yr(t,n('breach','break')-.1,T_.cross-.3,.3));
F.attack=(v,t)=>v==B?Math.max(k(t,T_.wall+.2,3.0,sm)*(1-k(t,T_.homes-.3,.6)),k(t,T_.storm-.2,5.2,sm)*(1-k(t,T_.cross-.7,.4))):k(t,T_.storm-.2,5.2,sm)*(1-k(t,T_.cross-.7,.4))+.5*k(t,T_.left,4,sm);
F.lurk=t=>k(t,T_.recap+.3,.5);
F.mark=(v,i,t,s)=>{if(s==0)return 0;if(s==3)return .9;return v==R&&t>T_.queue-.5&&t<T_.wall?.5:v==G&&t>T_.argue-.5&&t<T_.gate?.5:.95};
F.lit=(v,t)=>v==2&&t<0?0:1-.75*k(t,tD+.2,.5);F.labOn=(v,t)=>1-k(t,tD-.1+[0,.45,.9][v],.35);F.hid=(v,t)=>t>T_.left+.2;F.showSick=()=>1;F.noDose=t=>t>tD+.4;F.spoil=()=>0;F.hudOut=DU-2.2;
F.trader=()=>null;const lost=[...Array(25)].map((_,h)=>{for(let d=9;d<=14;d++)for(let m=0;m<4;m++)if(st(B,h+m*25,d)==4)return 1;return 0});F.litH=(v,h,t)=>v==B&&lost[h]&&t>T_.homes-.5&&t<T_.market?1-k(t,n('homes','windows')-.5+h1(h,3)*2.2,.25):1;
// fire arrows from the wall in the storm
F.fires=t=>{const o=[];for(let v=0;v<3;v++){const t0=v==B&&t<T_.homes?T_.wall+1.2:T_.storm+1.6,t1=v==B&&t<T_.homes?T_.homes-.6:n('breach','three')+1.4;if(t<t0||t>t1)continue;for(let i=0;i<26;i++){const u=((t-t0)*.9+h1(i,81+v))%1.15;if(u>1)continue;const a=PI/2+(h1(i,82)-.5)*1.5+.0,r0=34,r1=44+16*h1(i,83+Math.floor((t-t0)*.9+h1(i,81+v))),p=L(v,r0*Math.cos(a),r0*Math.sin(a)),q=L(v,r1*Math.cos(a),r1*Math.sin(a));o.push([mix(p[0],q[0],u),mix(11,5,u)+15*u*(1-u),mix(p[1],q[1],u),u>.92?6:1.6,1.1])}}return o};
F.stage=t=>{M.VIAL.forEach(q=>q.visible=false);const put=(v,p,s=1.4,rz=0)=>{const q=M.VIAL[v],w=L(v,p[0],p[1]);q.visible=true;q.position.set(w[0],3.8+p[2],w[1]);q.rotation.set(rz,window.TT*1.6,0);q.scale.setScalar(s)};
 if(t>T_.queue-.4&&t<inT+1)put(R,[0,LB[1]+4.6,5.0+.15*Math.sin(t*2.4)]);if(t>T_.argue-.4&&t<T_.gate-.4)put(G,[0,LB[1]+4.6,5.0+.15*Math.sin(t*2.4)]);
 // the last dose of each village sinks and goes out
 if(t>T_.next&&t<DU-1.0){const u=k(t,n('next','one')-.2,.8);const e=k(t,n('next','episode')-.5,.7);put(R,[0,LB[1],9+3*u+22*e+.5*Math.sin(t*2)],1.6+2.6*u+13*e)}};
F.CK=[ck(0,R,0,4,96,44,64),ck(1.0,R,0,3,106,42,56),[n('recap','eight')-.1,0,0,26,46,430],ck(n('recap','red')+.4,R,0,3,128,42,70),ck(B_('recap')+.3,R,0,3,138,42,52),
ck(T_.lines+.3,R,2,2,146,46,40),ck(n('lines','line'),R,0,0,156,50,80),ck(n('lines','eighteen'),R,0,0,172,50,86),ck(B_('lines')+.4,R,0,2,186,48,74),
ck(T_.queue+.2,R,1,2,150,40,44),ck(inT-.1,R,0,-2.4,118,30,20),ck(inT+.8,R,0,-1,112,32,24),ck(n('queue','seventeen')+.1,R,1,3,130,42,42),ck(B_('queue')+.4,R,0,4,140,48,70),
ck(T_.wall+.1,B,0,34,-90,46,110),ck(n('wall','nineteen')+.1,B,12,33,-150,34,36,2.4),ck(n('wall','stand')+.3,B,20,29,-136,30,26,3.6),ck(n('wall','nothing')+.1,B,0,41,-128,44,54),ck(B_('wall')+.3,B,-4,38,-104,42,60),
ck(T_.homes+.2,B,0,8,-60,50,84),ck(n('homes','windows')+.2,B,-20,-18,-20,42,40),ck(n('homes','fourteen')-.2,B,0,24,-90,46,70),ck(n('homes','eighteen')+.2,B,0,38,-84,40,44),ck(B_('homes')+.4,B,0,45,-76,42,52),
ck(T_.market-.0,G,0,4,40,46,96),ck(n('market','people')+.1,G,9,0,-30,36,30),ck(n('market','line')-.2,G,8.6,-3,-10,34,23),ck(n('market','stops')-.1,G,8.6,-3,8,34,19),ck(B_('market')+.4,G,4,0,20,46,60),
[T_.chart+.1,0,0,30,50,470],[n('chart','thirty'),10,10,22,52,520],[B_('chart')+.4,0,0,14,52,500],
ck(T_.argue+.3,G,0,2,-30,46,54),ck(n('argue','sick')+.1,G,0,1,-16,38,27),ck(n('argue','lab')+.1,G,0,-1,4,32,20),ck(B_('argue')+.4,G,0,-1,22,34,26),
ck(T_.gate+.1,R,0,30,100,46,70),ck(gd[0]+.2,R,0,38,150,38,34),ck(gd[1]+.4,R,0,40,158,38,34),ck(gd[2]+.4,R,0,41,166,40,40),ck(gd[3]+.3,R,0,42,172,42,48),ck(B_('gate')+.4,R,0,46,176,48,84),
ck(T_.guards+.2,R,-8,32,150,40,60),ck(n('guards','falling')-.1,R,31.0,12.8,182,42,30,3),ck(n('guards','it')-.1,R,31.0,12.8,192,40,24,3),ck(n('guards','twenty'),R,-6,33,150,36,40,2),ck(B_('guards')+.4,R,0,30,130,44,70),
[T_.storm+.2,-20,10,60,46,420],ck(n('storm','storm')+.5,B,0,46,-150,48,96),ck(n('storm','twenty')-.32,B,0,44,-140,46,80),
ck(n('storm','twenty')-.02,R,0,41,140,42,46),ck(n('storm','twenty',1)-.30,R,0,40,150,40,40),ck(n('storm','twenty',1)-.02,G,0,41,18,42,46),ck(n('storm','forty')-.30,G,0,40,28,40,40),ck(n('storm','forty')-.02,B,0,41,-100,42,50),ck(B_('storm')+.3,B,0,39,-90,40,40),
ck(n('breach','walls')+.2,B,0,36,-84,38,30),ck(n('breach','three',1)-.30,B,0,35,-80,38,30),ck(n('breach','three',1)-.02,R,0,33,142,40,34),ck(n('breach','four')-.30,R,0,32,150,40,31),ck(n('breach','four')-.02,G,0,33,20,40,34),ck(n('breach','six')-.30,G,0,32,28,40,31),ck(n('breach','six')-.02,B,0,33,-102,40,34),ck(B_('breach')+.5,B,0,34,-90,44,60),
[T_.cross+.3,0,0,50,48,480],ck(n('cross','red')+.3,R,0,2,130,46,84),ck(n('cross','gold')+.2,G,0,2,10,46,84),ck(tC+.5,G,0,0,24,42,50),ck(B_('cross')+.4,G,0,-4,34,38,34),
ck(T_.dark+.1,G,0,-5,20,32,24,1),ck(tD-.2,R,0,-4,130,40,60),[tD+.7,0,0,40,48,500],ck(n('dark','people')+.1,B,0,-5,-110,36,30,1),ck(B_('dark')+.4,B,0,-5,-96,32,20,1.4),
[T_.left+.3,0,0,20,46,400],[n('left','more'),0,0,34,42,300],[n('left','hundred')+.4,-20,10,52,46,250],[B_('left')+.4,-30,20,66,46,240],
[T_.next+.4,-60,40,90,46,190],ck(n('next','lines')+.2,R,0,2,120,48,84),ck(n('next','one')+.6,R,0,4,134,44,64,6),ck(n('next','everything')+.2,R,0,4,140,42,74,10),[n('next','episode')+.2,-20,16,60,46,420],[B_('next')+.4,0,8,40,46,520],[DU+1,0,8,32,47,570]];
const C3=v=>M.VCEN[v];const pinV=(v,q,s=NAME[v],h=16,dy=-150,fs=60)=>{const c=C3(v);tag(s,M.pj(c[0],h,c[1]),0,dy,q,VC[v],fs)};
F.under=(t,lt)=>{let q;q=g(t,T_.lines+.3,T_.queue-.2);if(q>0)web(R,day(t),q,{meets:.12,w:.75});q=g(t,n('market','spent')+.2,T_.chart-.2);if(q>0)web(G,11,q,{meets:.16,w:.85});
 q=g(t,T_.chart+.2,T_.argue-.4);if(q>0)for(const v of[B,R,G])web(v,11,q,{meets:.03,w:.62});q=g(t,n('next','lines')-.6,DU-1.6);if(q>0){web(R,21,q,{meets:0,w:mix(.8,.6,k(t,n('next','episode')-.4,.6))});const z=k(t,n('next','episode')-.4,.6);if(z>0){web(B,21,q*z,{meets:0,w:.6});web(G,21,q*z,{meets:0,w:.6})}}
};
const inf_=(v,d)=>DAY(v,d)[2]+DAY(v,d)[3];
F.draw=(t,lt)=>{let q;
 chip('MEANWHILE, ON DAY 11',540,430,pop(t,T_.market+.15)*(1-k(t,n('market','line')-.2,.25)),{fs:62,c:AM});
 bigN('100','DAY 8, STILL HOME IN RED',560,pop(t,n('recap','red')-.1)*(1-k(t,T_.lines-.4,.25)),RD,320);
 bigN('18','SICK AT THE SAME TIME',560,pop(t,n('lines','eighteen')-.05)*(1-k(t,T_.queue-.3,.25)),GN,320);
 chip('ONE DOSE',540,430,pop(t,n('queue','one'))*(1-k(t,n('queue','seventeen')-.2,.2)),{fs:74,c:CY});bigN('17','SENT HOME',560,pop(t,n('queue','seventeen')-.05)*(1-k(t,T_.wall-.4,.25)),RD,300);
 chip('19 GUARDS',540,430,pop(t,n('wall','nineteen')-.05)*(1-k(t,n('wall','nothing')-.2,.2)),{fs:74,c:BL});chip('NOTHING GETS OVER',540,430,pop(t,n('wall','nothing'))*(1-k(t,T_.homes-.4,.25)),{fs:66,c:WH});
 bigN('−18','PEOPLE IN BLUE BY DAY 14',1130,pop(t,n('homes','eighteen')-.05)*(1-k(t,T_.market-.5,.25)),BL,300);
 q=g(t,n('market','people')-.2,T_.chart-.3);for(const j of[0,1,2,8])tag(j==2?'SAFE':'',[0,0,false],0,0,0,CY);chip('THE LINE STOPS HERE',540,430,pop(t,n('market','stops')-.1)*(1-k(t,T_.chart-.4,.25)),{fs:66,c:CY});
 q=g(t,T_.chart+.3,T_.argue-.5);if(q>0){panel(90,900,900,500,q);txt('INFECTED ON DAY 11',540,956,46,WH,'center','B',q);[[B,'thirty',0],[R,'twenty',0],[G,'nineteen',0]].forEach(([v,wd],i)=>{const z=k(t,n('chart',wd)-.1,.8,out),y=1050+i*112,m=inf_(v,11);txt(NAME[v],130,y,46,VC[v],'left','B',q);X.globalAlpha=q;X.fillStyle='rgba(255,255,255,.10)';X.fillRect(280,y-28,560,56);X.fillStyle=VC[v];X.fillRect(280,y-28,560*m/40*z,56);X.globalAlpha=1;txt(String(Math.round(m*z)),950,y,68,WH,'right','B',q)})}
 q=g(t,n('argue','sick')-.1,T_.gate-.5);chip('THE SICK WAIT',300,430,pop(t,n('argue','sick'))*(1-k(t,T_.gate-.5,.2)),{fs:52,c:GN});chip('THE HEALTHY WALK IN',700,530,pop(t,n('argue','healthy'))*(1-k(t,T_.gate-.5,.2)),{fs:52,c:GO});
 [['−1','DAY 13',0],['−1','DAY 14',1],['−3','DAY 15',2],['−8','DAY 16',3]].forEach(([s,d,i])=>bigN(s,'RED, '+d,1130,pop(t,gd[i]+.25)*(1-k(t,i<3?gd[i+1]+.05:T_.guards-.4,.18)),RD,[230,240,280,360][i]));
 q=g(t,n('guards','twenty')-.3,T_.storm-.5);if(q>0){panel(150,440,780,250,q);const u=k(t,n('guards','eleven')-.3,.7),c=Math.round(mix(20,11,u));txt(`RED GUARDS: ${c}`,540,500,58,WH,'center','B',q);for(let i=0;i<20;i++){X.globalAlpha=q;X.fillStyle=i<c?RD:'rgba(255,255,255,.14)';const x=212+(i%10)*68,y=560+Math.floor(i/10)*58;X.beginPath();X.arc(x+18,y,11,0,7);X.fill();X.beginPath();X.roundRect(x+4,y+13,28,24,8);X.fill()}X.globalAlpha=1}
 chip('DAY 16: THE STORM',540,430,pop(t,T_.storm+.2)*(1-k(t,n('storm','twenty')-.3,.2)),{fs:72,c:IC});
 [[25,R,n('storm','twenty'),n('storm','twenty',1)-.15],[29,G,n('storm','twenty',1),n('storm','forty')-.15],[43,B,n('storm','forty'),T_.breach-.2]].forEach(([c,v,a,b])=>bigN(String(c),'AT THE '+NAME[v]+' WALL',560,pop(t,a)*(1-k(t,b,.15)),GN,300));
 chip('ALL THREE BREAK',540,430,pop(t,n('breach','walls'))*(1-k(t,n('breach','three',0)-.15,.15)),{fs:74,c:RD});[[3,R,n('breach','three',1),n('breach','four')-.12],[4,G,n('breach','four'),n('breach','six')-.12],[6,B,n('breach','six'),T_.cross-.5]].forEach(([c,v,a,b])=>bigN(String(c),'BITTEN IN '+NAME[v],560,pop(t,a)*(1-k(t,b,.15)),VC[v],300));
 // Red against Gold, day by day
 q=g(t,T_.cross+.1,T_.dark-.5);if(q>0){panel(80,900,920,520,q);txt('PEOPLE ALIVE',540,952,44,WH,'center','B',q);const x=d=>150+(d-8)/11*780,y=p=>1350-(p-50)/50*340;for(let p=50;p<=100;p+=25){line([[150,y(p)],[930,y(p)]],'#ffffff',1.5,.14*q);txt(String(p),136,y(p),26,'#9fb6b0','right','B',q)}const u=8+11*k(t,T_.cross+.2,n('cross','gold')-T_.cross,sm);for(const v of[B,R,G]){const P_=[];for(let d=8;d<=Math.floor(u);d++)P_.push([x(d),y(DAY(v,d)[1])]);const d0=Math.floor(u);if(d0<19)P_.push([x(u),y(mix(DAY(v,d0)[1],DAY(v,d0+1)[1],u-d0))]);line(P_,VC[v],v==B?5:9,(v==B?.5:1)*q);const e=P_[P_.length-1];dot(e[0],e[1],v==B?7:13,VC[v],q)}txt('DAY 8',150,1392,26,'#9fb6b0','left','B',q);txt('DAY 19',930,1392,26,'#9fb6b0','right','B',q)}
 bigN('72','RED',600,pop(t,n('cross','seventy'))*(1-k(t,n('cross','gold')-.1,.2)),RD,280);bigN('73','GOLD TAKES THE LEAD',600,pop(t,n('cross','seventy',1))*(1-k(t,T_.dark-.5,.25)),GO,280);
 chip('NO MORE DOSES',540,430,pop(t,tD+.5)*(1-k(t,T_.left-.4,.25)),{fs:76,c:RD});
 bigN('9','NIGHTS LEFT',560,pop(t,n('left','nine'))*(1-k(t,n('left','more')-.2,.2)),AM,300);bigN('167','OUTSIDE THE WALLS',560,pop(t,n('left','hundred')-.1)*(1-k(t,T_.next-.4,.25)),GN,300);
 bigN('1','DOSE CHANGED EVERYTHING',560,pop(t,n('next','one'))*(1-k(t,n('next','episode')-.4,.25)),CY,320);
 q=pop(t,n('next','episode')-.05);if(q>.01){chip('NEXT: EPISODE 3',540,452,q,{fs:84,c:AM});chip('ONE THOUSAND OUTBREAKS',540,590,pop(t,n('next','find')-.2),{fs:62,c:CY})}
};
go();
