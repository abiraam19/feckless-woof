// One Dose a Day, Episode 1: Patient Zero
import{T,X,M,P,cl,io,out,mix,k,pop,lin,sm,n,A_,B_,PI,WH,RD,BL,GO,GN,CY,AM,IC,VC,NAME,DU,LN,KIT,ss_,key,yr,h1,route,bigN,ring3,PC,panel,st,DAY,dose,L,POS,TR,F,day,dayF,tod,cam,door,base,web,vial,go,SIM}from'./kit.js';
const{line,circ,dot,glow,txt,chip,tag,arrow}=KIT,D_=180/PI,R=0,B=1,G=2,az=M.VPHI.map(a=>a*D_);az[1]=-122;
const T_=Object.fromEntries(['open','island','rules','dose','trader','web','choose','red','blue','gold','boy','wait','night','dawn','count','next'].map(q=>[q,A_(q)]));
const BOY=75,BAK=25,GRD=3,GRD5=7,W5=31,AL=68;                         // people who carry the story; every one is a person in the simulation
const GA_=PI/2+1.5*17.2*PI/180;const bin=[n('red','three')+.2,n('red','nobody'),n('red','three',1)+.1];const g1=n('gold','first')-.2;
F.DK=[[0,1],[bin[0],1],[bin[1],2],[bin[2],3],[B_('red')+.3,3],[T_.blue-.2,1],[B_('gold')+.5,1],[T_.boy-.3,5],[B_('wait')+.4,5],[T_.night,6],[B_('night')+.3,6],[T_.dawn-.2,8],[B_('count')+.4,8],[T_.next+1.2,8.02],[n('next','later')+.2,9],[DU+1,9]];
F.HK=[[0,22],[T_.island,22.6],[T_.rules-.3,23],[T_.rules+.3,24+22.4],[B_('rules'),24+22.6],[T_.dose+.4,24+22.7],[B_('dose')+.4,24+23],[T_.trader,48+7.2],[B_('trader'),48+16.6],[T_.web+.3,48+18.7],[B_('web')+.4,48+21.8],[T_.choose,48+22.2],[T_.red+.2,48+22.6],[bin[0],48+23.5],[bin[1],72+23],[bin[2],96+23],[T_.blue,96+23.4],[B_('blue'),96+23.8],[T_.gold+.2,96+24],[B_('gold'),96+24.6],[T_.boy,144-1.4],[B_('wait'),144-.6],[T_.night,144],[B_('night'),144+2],[T_.dawn,168+4.2],[B_('dawn'),168+5.0],[T_.count+.2,168+6.7],[B_('count'),168+7.6],[T_.next+.8,168+20.8],[DU+1,168+22.5]];
F.rain=t=>.55*yr(t,T_.boy-.6,T_.night-.4,.8);F.fog=t=>.45*yr(t,T_.night-.4,T_.count,1.2)+.25*yr(t,T_.trader-.6,T_.trader+3,1);
F.MODE=[[['night',0],['day',T_.trader-1],['night',T_.web],['sleep',T_.night+1],['crowd',T_.count-1.4],['night',T_.next+.4]],[['night',0],['day',T_.trader-1],['night',T_.web],['sleep',T_.night+1],['crowd',T_.count-1.4],['night',T_.next+.4]],[['night',0],['day',T_.trader-1],['night',T_.web],['day',T_.gold-.8],['night',T_.boy-.4],['sleep',T_.night+1],['crowd',T_.count-1.4],['night',T_.next+.4]]];
const LB=M.LAB,labSpot=[0,LB[1]+7.6];
// the three who turn: from the door, through the gate, up into the trees
const OUT3=[32,56,75],exit=(v,i,t)=>{const t0=v==B?n('dawn','three')-.9:n('dawn','same')-.7,j=OUT3.indexOf(i),u=(t-t0-j*.35)*4.6,g=door(SIM.house[i],Math.floor(i/25)),pt=[g,[Math.sign(g[0])*3+ (j-1)*1.2,20],[(j-1)*1.5,30],[(j-1)*1.6,44],[(j-1)*3,62],[(j-1)*5,84]];let d=Math.max(0,u);for(let q=1;q<pt.length;q++){const l=Math.hypot(pt[q][0]-pt[q-1][0],pt[q][1]-pt[q-1][1]);if(d<l||q==pt.length-1){const f=Math.min(1,d/l);return[mix(pt[q-1][0],pt[q][0],f),mix(pt[q-1][1],pt[q][1],f),Math.atan2(pt[q][1]-pt[q-1][1],pt[q][0]-pt[q-1][0]),u>0?1:0]}d-=l}};
F.actor=(v,i,t,md,s)=>{
 if(i==AL&&t>T_.rules-1&&t<T_.dose-.2){return[-1.5,4.2,PI/2,t>n('rules','sick')?4:t>n('rules','fine')&&t<n('rules','then')?3:0]}
 if(v==R&&t>T_.red-.4&&t<T_.blue-.3&&i<3)return[[2.2,5.6,-1.6][i],LB[1]+[6.4,6.6,6.2][i],[0,PI/2,0][i],i==0?2:0];
 if(v==G&&i==BAK&&t>g1-.6&&t<B_('gold')+.6)return[labSpot[0],labSpot[1],-PI/2,t>g1+1.2?3:0];
 if(i==BOY&&t>T_.boy-.6&&t<T_.night+.2){if(v==R&&t>n('boy','dose')-.9){const u=k(t,n('boy','lives')-.3,.5);return[labSpot[0],labSpot[1],-PI/2,u>.5?3:0]}return[...door(0,3).slice(0,2),Math.atan2(-M.HP[0][1],-M.HP[0][0]),4]}
 if(v==B&&i==GRD5&&t>T_.wait-.6&&t<T_.night)return[7,28,PI/2,t>n('wait','guard')?3:0];
 if(v==G&&i==W5&&t>T_.wait-.6&&t<T_.night)return[labSpot[0],labSpot[1],-PI/2,t>n('wait','market')?3:0];
 if(v==G&&t>T_.gold-1&&t<g1-.4&&i>34&&i<100&&SIM.meets[0].some(([a,b])=>a==BAK&&b==i||b==BAK&&a==i)){const s=M.STALL[M.BAKE],j=i*2.39996,r=2.6+(i%5)*.75,a=Math.atan2(-s[1],-s[0])+((i*.37)%1-.5)*2.1;return[s[0]+r*Math.cos(a),s[1]+r*Math.sin(a),a+PI,i%3?0:3]}
 if(v!=R&&OUT3.includes(i)&&t>T_.dawn-.9){return t>T_.count-.5?null:null}
 if(md=='crowd'&&v!=R&&SIM.role[i]!='guard')return undefined;
};
F.walkers=t=>{const o=[];if(t>T_.dawn-.7&&t<T_.count+.4)for(const v of[B,G])for(const i of OUT3){const s=exit(v,i,t),p=L(v,s[0],s[1]);o.push([p[0],p[1],M.hdg(v,s[2]),s[3]?.8:.1])}return o};
F.gate=(v,t)=>{const o=(a,b)=>k(t,a,.9)*(1-k(t,b,.8));return Math.max(yr(t,T_.trader-1,B_('trader')+.8,.8),v==B?o(n('dawn','gate')-.3,B_('dawn')+.2):0,v==G?o(n('dawn','then')-.3,B_('dawn')+1.2):0,v==B?o(n('blue','walks')-.6,n('blue','comes')):0)};
F.attack=(v,t)=>k(t,n('night','come')-.2,4.2,sm)*(1-k(t,T_.dawn-1.0,.8));F.lurk=t=>k(t,T_.blue+1,.6)*(1-k(t,T_.gold-.4,.4))+k(t,T_.night-.6,.6)*(1-k(t,T_.dawn+.2,.6))+k(t,T_.next+.6,.6);
F.mark=(v,i,t,s)=>{if(s==0&&!(i==AL&&t>T_.rules&&t<T_.dose))return 0;if(i==AL&&t>T_.rules-.2&&t<T_.dose-.2)return k(t,n('rules','infected'),.4);if(s==3)return .9;if(t<n('web','three')-.4)return 0;if(s==1)return t<T_.boy?.8:.9*k(t,n('next','carrying')-.4,.6)+.0;return .95};
F.look=(v,i,t,s)=>v==R&&i==BOY&&t<n('boy','dose')+.45?2:s;F.lit=(v,t)=>1;F.labOn=(v,t)=>1;F.hid=()=>0;F.showSick=t=>t>T_.boy-.5;F.noDose=()=>0;F.spoil=t=>bin.some(b=>t>b+.5&&t<b+.9);F.fires=()=>[];F.hudOut=DU-2.2;
// the trader: up from the dock road, round the ring, in and out of each gate
const arcp=(a0,a1,m=7)=>[...Array(m)].map((_,i)=>{const a=(a0+(a1-a0)*i/(m-1))/D_;return[M.RR*Math.cos(a),M.RR*Math.sin(a)]});
const gt=v=>[L(v,0,43),L(v,.6,24),L(v,-3.2,12.6),L(v,1.2,25),L(v,-1,43)];const TP=[...arcp(96,138,4),...gt(R),...arcp(158,260,8),...gt(G),...arcp(280,382,8),...gt(B)],TC=new T.CatmullRomCurve3(TP.map(p=>new T.Vector3(p[0],0,p[1])),false,'centripetal');TC.arcLengthDivisions=600;const TLN=TC.getLength(),uAt=i=>{const L_=TC.getLengths(600);return L_[Math.round(i/(TP.length-1)*600)]/TLN};
const uR=uAt(6),uG=uAt(19),uB=uAt(32);
const tS=n('trader','sells'),TK=[[T_.trader-1.4,0],[n('trader','ring')+.2,uR*.62],[n('trader','gates')+.2,uR*.93],[tS+.1,uR],[n('trader','shakes')+1.0,uR+.004],[B_('trader')-.5,uG*.98],[B_('trader')+.7,uB]];
const trU=t=>key(TK,t,lin)[0];F.trader=t=>{if(t<T_.trader-1.4||t>T_.web+.8)return null;const u=trU(t),p=TC.getPointAt(cl(u)),q=TC.getPointAt(cl(u+.002)),s=trU(t+.1)-u;const st_=t>tS&&t<n('trader','shakes')+1.1;return[p.x,p.z,st_?M.hdg(R,-PI/2):Math.atan2(q.z-p.z,q.x-p.x),st_?(t>n('trader','shakes')?2:0):1,k(t,n('trader','already')-.1,.4)]};
const vs=(v,p,q=0)=>{const g=M.VIAL[v],w=L(v,p[0],p[1]);g.visible=true;g.position.set(w[0],3.8+p[2],w[1]);g.rotation.set(p[4]||0,window.TT*1.6,0);g.scale.setScalar(p[3]||1)};
F.stage=t=>{M.VIAL.forEach(g=>g.visible=false);const lb=[LB[0],LB[1]+4.6,5.4];
 if(t<T_.island)vs(R,[...lb.slice(0,2),5.6+.2*Math.sin(t*2),1.5]);
 if(t>T_.dose-.3&&t<T_.trader-.8){const d=n('dose','spoils')-.4,u=k(t,d,.7,x=>x*x);vs(R,[mix(0,5.4,k(t,n('dose','morning'),.7)),LB[1]+4.7,mix(4.6+1.2*k(t,T_.dose+.6,1)+.15*Math.sin(t*2),.6,u),1.5,u*2.4])}
 if(t>T_.red&&t<T_.blue-.4)for(const b of bin){if(t>b-1.0&&t<b+.6){const u=k(t,b-.1,.45,x=>x*x);vs(R,[mix(1.8,5.4,k(t,b-.6,.5)),LB[1]+4.7,mix(4.6,.6,u),1.4,u*2])}}
 const give=(v,t0,p)=>{if(t>t0-1.2&&t<t0+.5){const u=k(t,t0-.6,.7);vs(v,[mix(0,p[0],u),mix(LB[1]+4.6,p[1],u),mix(4.6,2.6,u)+1.5*Math.sin(u*PI),1.25*(1-k(t,t0+.15,.3))+.01])}};
 give(G,g1+1.0,labSpot);give(R,n('boy','dose')+.35,labSpot);give(B,n('wait','guard')-.05,[7,28]);give(G,n('wait','market')-.05,labSpot);give(B,n('blue','guards')+.1,[34.1*Math.cos(GA_),34.1*Math.sin(GA_)-2])};
const at=(v,u,w)=>L(v,u,w),ck=(t,v,u,w,a,el,h,dy)=>[t,...at(v,u,w),a,el,h,dy||0];
const bd=door(0,3),be=door(56%25,2),gA=[34.1*Math.cos(GA_),34.1*Math.sin(GA_)];
F.CK=[[0,0,8,8,46,600],[.55,0,8,14,45,575],[n('open','villages')+.2,0,10,28,38,470],ck(n('open','hundred')+.1,R,2,2,96,40,86),ck(n('open','only')+.1,R,0,-3,110,34,40,2),ck(B_('open')+.3,R,0,-4,128,28,21,2.4),
[T_.island+.3,-10,20,60,30,560],[n('island','old')-.1,0,6,38,36,300],[n('island','volcano')+.2,0,0,20,46,74],ck(n('island','houses')+.1,B,-4,-6,-70,40,110),ck(n('island','walls')+.2,B,6,32,-150,34,60),ck(n('island','lab')-.1,B,0,-6,-120,34,34,1),ck(B_('island')+.3,B,0,-6,-104,30,24,1.6),
ck(T_.rules+.2,G,0,4,-20,44,76),ck(n('rules','infected')-.1,G,-1.5,3.4,0,46,26),ck(n('rules','two'),G,-1.5,3.2,14,44,18),ck(B_('rules')+.4,G,-1.5,3.4,32,46,22),
ck(T_.dose+.1,R,0,-4,150,34,60),ck(n('dose','single')-.1,R,0,-4.6,120,24,15,2.4),ck(n('dose','good'),R,1.5,-4.6,108,26,17,2),ck(B_('dose')+.4,R,3.6,-4.6,96,34,17,.2),
[T_.trader-.1,20,84,24,34,90],[n('trader','ring')+.1,-30,80,34,36,150],[n('trader','gates')-.1,-40,40,46,44,420],ck(n('trader','gates')+.7,R,0,26,130,38,90),ck(tS+.3,R,-2.6,12,132,30,28),ck(n('trader','hands')+.2,R,-2.6,12,150,28,19),ck(n('trader','already')+.1,R,-2.6,12.6,158,34,20),ck(B_('trader')+.1,R,-2,14,150,36,30),[T_.web+.5,0,-10,30,48,500],
ck(n('web','passed')+.5,G,0,2,10,46,110),ck(n('web','three')+.6,G,0,2,-6,44,80),[n('web','see')+.2,0,0,14,50,520],[B_('web')+.5,0,4,26,48,560],
[T_.choose+.3,0,4,30,46,540],[B_('choose')+.4,0,0,36,42,470],
ck(T_.red+.4,R,0,4,100,40,100),ck(n('red','sickest')+.2,R,0,-2,118,36,56),ck(n('red','three')-.1,R,3.4,-4,100,28,22,1),ck(B_('red')+.3,R,4,-4,82,32,20,.6),
ck(T_.blue+.1,B,0,20,-150,38,120),ck(n('blue','guards')+.2,B,gA[0],gA[1]-1,-160,28,24,4),ck(n('blue','turns')-.1,B,0,30,-130,48,66),ck(n('blue','gate'),B,0,42,-120,50,62),ck(B_('blue')+.4,B,0,50,-100,52,120),
ck(T_.gold+.2,G,2,2,-24,42,96),ck(n('gold','counts')+.1,G,9.4,-2.6,-34,36,36),ck(n('gold','handshakes')+.3,G,9.4,-3,-22,32,24),ck(g1+.5,G,0,-3,4,32,28,1),ck(n('gold','healthy')+.3,G,0,-1.6,10,26,16),ck(n('gold','because')+.6,G,0,2,24,40,60),ck(B_('gold')+.4,G,0,2,34,46,92),
ck(T_.boy-.1,B,bd[0],bd[1],-80,48,44),ck(T_.boy+.6,B,bd[0],bd[1],-68,40,18),ck(n('boy','same')+.5,B,bd[0],bd[1],-62,38,17),ck(n('boy','sick')+.15,G,bd[0],bd[1],54,40,18),ck(n('boy','all')+.1,G,bd[0],bd[1],60,38,17),ck(n('boy','villages')+.1,R,bd[0],bd[1],176,40,18),ck(n('boy','red')+.1,R,bd[0],bd[1],182,38,17),ck(n('boy','dose')-.1,R,0,-1.4,118,28,18,.4),ck(B_('boy')+.4,R,0,-1.4,104,26,15,.4),
ck(n('wait','dose')-.1,B,6,26,-30,44,46),ck(n('wait','guard')+.1,B,7,28,-14,36,19),ck(n('wait','market')-.2,G,0,-1.4,-10,30,22),ck(n('wait','market')+.4,G,0,-1.4,0,28,18),ck(n('wait','boy')+.2,G,bd[0],bd[1],50,42,22),ck(B_('wait')+.5,G,bd[0],bd[1],64,36,13),
ck(T_.night+.2,R,0,62,186,48,90),ck(n('night','forest')+.1,R,0,54,164,46,60),ck(n('night','eight'),R,0,46,150,42,50),ck(n('night','walls')+.1,R,2,38,96,30,36,2),ck(B_('night')+.5,R,2,36,82,32,46,1),
ck(T_.dawn+.3,B,0,6,-190,42,120),ck(n('dawn','gate')+.1,B,0,37,-94,36,34),ck(n('dawn','three')+.9,B,-1,42,-82,34,30),ck(n('dawn','then'),B,0,48,-120,48,80),ck(n('dawn','same')+.2,G,0,38,30,36,34),ck(B_('dawn')+.4,G,-1,43,42,34,30),
ck(T_.count+.4,R,0,4,90,42,84),ck(n('count','home'),R,0,3,104,36,50),ck(B_('count')+.3,R,0,3,122,34,44),
ck(T_.next+.4,R,0,2,130,46,90),ck(n('next','thirteen')+.2,R,0,0,150,48,84),ck(n('next','fine')+.1,R,0,0,166,46,78),[n('next','episode'),-20,20,60,46,420],[B_('next')+.3,0,8,40,46,520],[DU+1,0,8,32,47,570]];
const g=(t,a,b)=>k(t,a,.35)*(1-k(t,b,.3)),C3=v=>[M.VCEN[v][0],M.VCEN[v][1]];
const pinV=(v,q,h=16,dy=-150,fs=60)=>{const c=C3(v);tag(NAME[v],M.pj(c[0],h,c[1]),0,dy,q,VC[v],fs)};
F.under=(t,lt)=>{let q;
 q=g(t,n('web','three')-.6,T_.choose+.9);if(q>0){const far=k(t,n('web','see')-.3,.6),gr=k(t,n('web','three')-.6,1.1);for(const v of far>.02?[0,1,2]:[2])web(v,1,q*(v==2?1:far)*(1-.75*k(t,n('web','they')-.1,.4)),{meets:.16,w:mix(.9,.7,far),g:gr})}
 q=g(t,n('gold','counts')-.1,g1);if(q>0){const a=POS[G][BAK],p=M.pj(...a);X.globalCompositeOperation='lighter';let c=0;for(const[u,w]of SIM.meets[0]){const o=u==BAK?w:w==BAK?u:-1;if(o<0)continue;const e=M.pj(...POS[G][o]),z=k(t,n('gold','counts')+c*.07,.3);c++;line([p,[mix(p[0],e[0],z),mix(p[1],e[1],z)]],'#ffd97a',4,.75*q*z);dot(e[0],e[1],6,'#ffe9b0',q*z)}X.globalCompositeOperation='source-over'}
 q=g(t,T_.next+.7,DU-1.6);if(q>0)web(R,day(t),q,{meets:.10*(1-k(t,n('next','episode')-.4,.5)),w:mix(.8,.6,k(t,n('next','episode')-.3,.6))});q=g(t,n('next','episode')-.1,DU-1.6);if(q>0){web(B,9,q,{meets:0,w:.8});web(G,9,q,{meets:0,w:.8})}
};
const nHS=SIM.meets[0].filter(e=>e.includes(BAK)).length;
F.draw=(t,lt)=>{let q;
 q=g(t,n('open','villages')-.2,n('open','hundred')-.1);for(let v=0;v<3;v++)pinV(v,q*pop(t,n('open','three')+v*.16));
 bigN('100','PEOPLE EACH',640,pop(t,n('open','hundred'))*(1-k(t,n('open','only')-.2,.25)),WH,280);bigN('1','DOSE A DAY',560,pop(t,n('open','dose')-.1)*(1-k(t,T_.island-.5,.3)),CY,320);
 q=g(t,n('island','volcano')-.4,n('island','houses')-.2);tag('OLD VOLCANO',M.pj(0,50,0),0,-190,q,'#ff9a5a',50);tag('THE LAB',M.pj(...(p=>[p[0],10,p[1]])(at(B,0,LB[1]))),0,-190,g(t,n('island','lab')-.1,T_.rules-.5),CY,54);
 // the seven days
 q=g(t,n('rules','infected')-.2,T_.dose-.4);if(q>0){const x0=110,w=860/7,y=520;panel(80,y-120,920,250,q);const u=7*(t<n('rules','then')?k(t,n('rules','fine')-.1,n('rules','then')-n('rules','fine'),lin)*2/7:2/7+k(t,n('rules','then'),n('rules','turn')-n('rules','then'),lin)*5/7);txt(u<2.02?'LOOKS FINE':u<6.95?'SICK':'TURNS',540,y-72,56,u<2.02?CY:u<6.95?GN:'#ff6a5a','center','B',q);for(let i=0;i<7;i++){const on=u>i+.02;X.globalAlpha=q;X.fillStyle=on?(i<2?CY:i<6?GN:'#ff6a5a'):'rgba(255,255,255,.12)';X.beginPath();X.roundRect(x0+i*w+6,y-16,w-12,56,10);X.fill();X.globalAlpha=1;txt('DAY '+(i+1),x0+i*w+w/2,y+80,28,on?WH:'#8aa09c','center','B',q)}}
 chip('CURES ONE',540,430,pop(t,n('dose','cure'))*(1-k(t,n('dose','protect')-.15,.2)),{fs:68,c:GN});chip('OR PROTECTS ONE',540,430,pop(t,n('dose','protect')-.05)*(1-k(t,n('dose','morning')-.2,.2)),{fs:68,c:CY});chip('GONE BY MORNING',540,430,pop(t,n('dose','morning'))*(1-k(t,T_.trader-.7,.25)),{fs:64,c:RD});
 q=g(t,n('trader','ring')-.1,tS-.5);route(PC(...arcp(96,455,40)),k(t,n('trader','ring')-.1,1.5),AM,q,8,140);for(let v=0;v<3;v++)pinV(v,g(t,n('trader','three')-.1+v*.15,tS-.6),14,-130,52);
 q=g(t,tS-.1,B_('trader')-.4);tag(t<n('trader','already')?'THE TRADER':'INFECTED',M.pj(TR.p[0],TR.p[1]+1.2,TR.p[2]),0,-230,q,t<n('trader','already')?AM:GN,52);q=g(t,B_('trader')+.35,n('web','passed')+.2);if(q>0){const a=TC.getPointAt(cl(trU(t)));route(TC,cl(trU(t)),GN,q,8,160)}
 bigN('3','INFECTED IN EVERY VILLAGE',560,pop(t,n('web','three')-.05)*(1-k(t,n('web','see')-.2,.25)),GN,280);chip('WE CAN SEE IT',540,420,pop(t,n('web','see'))*(1-k(t,n('web','they')-.1,.2)),{fs:62,c:GN});chip("THEY CAN'T",540,420,pop(t,n('web','they'))*(1-k(t,T_.choose-.4,.25)),{fs:62,c:WH});
 q=g(t,T_.choose+.1,T_.red-.2);for(let v=0;v<3;v++)pinV(v,q*pop(t,n('choose','village')+v*.18),18,-160,66);chip('ONE RULE EACH',540,430,pop(t,n('choose','rule'))*(1-k(t,T_.red-.4,.2)),{fs:66,c:AM});
 chip('RED: THE SICKEST FIRST',540,372,pop(t,n('red','sickest')-.1)*(1-k(t,T_.blue-.4,.25)),{fs:58,c:RD});q=g(t,bin[0]-.3,T_.blue-.5);if(q>0){panel(300,980,480,150,q);for(let i=0;i<3;i++){const z=k(t,bin[i]+.2,.3);vial(390+i*150,1060,92,z>.5?'#59645a':CY,q);if(z>0){line([[352+i*150,1018],[mix(352,428,z)+i*150,mix(1018,1104,z)]],RD,10,q);line([[428+i*150,1018],[mix(428,352,z)+i*150,mix(1018,1104,z)]],RD,10,q)}}}
 chip('BLUE: THE GUARDS FIRST',540,372,pop(t,n('blue','protects')-.1)*(1-k(t,T_.gold-.4,.25)),{fs:58,c:BL});q=g(t,n('blue','walks')-.1,T_.gold-.5);if(q>0){const a=at(B,0,32),b=at(B,0,60);arrow(M.pj(a[0],5,a[1]),M.pj(b[0],5,b[1]),GN,q,11);if(t>n('blue','comes')){const c=at(B,16,64),d=at(B,16,40),e=at(B,-16,64),f=at(B,-16,40),z=k(t,n('blue','comes'),.4);arrow(M.pj(c[0],5,c[1]),M.pj(d[0],5,d[1]),RD,q*z,11);arrow(M.pj(e[0],5,e[1]),M.pj(f[0],5,f[1]),RD,q*z,11)}}
 chip('GOLD: WHO MEETS THE MOST',540,372,pop(t,n('gold','counts')-.1)*(1-k(t,T_.boy-.5,.25)),{fs:56,c:GO});q=g(t,n('gold','handshakes')-.3,g1+.1);if(q>0){const p=M.pj(...POS[G][BAK]);bigN(String(Math.round(nHS*k(t,n('gold','counts'),.9))),'HANDSHAKES TODAY',620,q*pop(t,n('gold','counts')),GO,240)}tag('THE BAKER',M.pj(...(p=>[p[0],p[1]+1.4,p[2]])(POS[G][BAK])),0,-240,g(t,n('gold','baker')-.4,n('gold','because')+.5),GO,56);
 for(const[v,a,b]of[[B,T_.boy+.2,n('boy','sick')-.35],[G,n('boy','sick')-.1,n('boy','villages')-.3],[R,n('boy','villages')-.05,n('boy','dose')-.4]])tag('THE SAME BOY',M.pj(...(p=>[p[0],p[1]+1,p[2]])(POS[v][BOY])),0,-250,g(t,a,b),VC[v],54);
 chip('CURED',540,430,pop(t,n('boy','lives')-.1)*(1-k(t,T_.wait-.3,.2)),{fs:80,c:CY});chip('A GUARD',540,430,pop(t,n('wait','guard'))*(1-k(t,n('wait','gold')-.1,.2)),{fs:66,c:BL});chip('A MARKET SELLER',540,430,pop(t,n('wait','market')-.1)*(1-k(t,n('wait','boy')-.2,.2)),{fs:62,c:GO});tag('STILL WAITING',M.pj(...(p=>[p[0],p[1]+1,p[2]])(POS[G][BOY])),0,-250,g(t,n('wait','keeps')-.1,T_.night-.4),GN,56);
 bigN('8','OUTSIDE THE WALL',560,pop(t,n('night','eight'))*(1-k(t,n('night','walls')-.1,.25)),GN,280);chip('THE WALLS HOLD',540,430,pop(t,n('night','walls')+.1)*(1-k(t,T_.dawn-.5,.25)),{fs:66,c:WH});
 bigN('−3','BLUE, DAY 8',560,pop(t,n('dawn','three'))*(1-k(t,n('dawn','then')-.1,.25)),BL,280);bigN('−3','GOLD, DAY 8',560,pop(t,n('dawn','same'))*(1-k(t,T_.count-.4,.25)),GO,280);
 bigN('100','STILL HOME IN RED',560,pop(t,n('count','hundred')-.1)*(1-k(t,n('count','genius')+.1,.3)),RD,320);
 bigN('13','CARRYING IT IN RED',560,pop(t,n('next','thirteen'))*(1-k(t,n('next','episode')-.4,.25)),GN,300);
 q=pop(t,n('next','episode')-.05);if(q>.01){chip('NEXT: EPISODE 2',540,452,q,{fs:84,c:AM});chip('THE SPREAD',540,590,pop(t,n('next','lines')),{fs:70,c:GN})}
};
go();
