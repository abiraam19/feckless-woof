// One Dose a Day, Episode 3: One Thousand Outbreaks
import{T,X,M,P,cl,io,out,mix,k,pop,lin,sm,n,A_,B_,PI,WH,RD,BL,GO,GN,CY,AM,IC,VC,NAME,DU,LN,KIT,ss_,key,yr,h1,route,bigN,ring3,PC,panel,st,DAY,dose,L,POS,TR,F,day,dayF,tod,cam,door,base,web,vial,go,SIM,ZL}from'./kit.js';
const{line,circ,dot,glow,txt,chip,tag,arrow}=KIT,D_=180/PI,R=0,B=1,G=2,LB=M.LAB,RUL=['sick','guard','meet'];
const T_=Object.fromEntries(['open','red','blue','gold','boy','dawn','out1','out2','out3','count','free','why','rewind','found','gone','thousand','end'].map(q=>[q,A_(q)]));
const g=(t,a,b)=>k(t,a,.35)*(1-k(t,b,.3)),ck=(t,v,u,w,a,el,h,dy)=>[t,...L(v,u,w),a,el,h,dy||0];
const HER=33,BOY=75,her=M.STALL[4],hA=Math.atan2(-her[1],-her[0]),alive=[0,1,2].map(v=>[...Array(100).keys()].filter(i=>SIM.v[RUL[v]].days[29][7][i]!='4')),lost=alive.map(a=>100-a.length);
const nev=alive[G].filter(i=>SIM.v.meet.days[29][7][i]!='3');      // the fifteen who never had a dose
const tN=n('red','night')-.1,tR0=n('rewind','rewound')-.2,tR1=B_('rewind')+.2,tF=T_.found,tG0=T_.gone+.2,tG1=n('gone','gone')-.1,tE=T_.end-.4;
F.alt=t=>t>tG0-.05&&t<T_.thousand-.5;
F.DK=[[0,21],[T_.red-.1,21],[n('red','twenty'),23],[B_('red')+.3,23],[T_.blue,26],[B_('blue')+.3,27],[T_.gold-.2,25],[B_('gold')+.3,25],[T_.boy-.2,27],[B_('boy')+.4,27],[T_.dawn+.4,30],[tR0,30],[tR0+1.6,1],[tR1+.1,1],[tF-.2,4],[tG0,4],[tG1,30],[T_.thousand-.4,30],[DU+1,30]];
F.HK=[[0,22.4],[T_.red,23.4],[B_('red')+.5,24.7],[B_('red')+.51,24*3+21.4],[T_.blue,24*3+22],[B_('blue'),24*3+23.4],[T_.gold,24*3+20.9],[B_('gold'),24*3+21.8],[T_.boy,24*3+23],[B_('boy'),24*3+24.6],[T_.dawn,96+4.0],[n('dawn','sun'),96+5.9],[n('dawn','forest'),96+6.7],[T_.out1,96+7.4],[T_.out2,96+7.7],[T_.out3,96+7.9],[T_.count,96+8.3],[B_('why'),96+9.2],[tR0-.02,96+9.4],[tR0+.35,96+18.6],[tR0+.8,96+21.6],[tG1,96+22.6],[T_.thousand,96+23],[B_('thousand')-.2,96+24],[tE-.02,96+24.2],[tE,120+6.9],[DU,120+7.9]];
F.rain=t=>.30*yr(t,.2,T_.blue-.4,.8);F.fog=t=>.20*yr(t,T_.open-.4,T_.gold,1)+.16*yr(t,T_.dawn-.4,T_.out1+1,1.4);
F.MODE=[[['sleep',0],['pack',T_.dawn-.6],['out',n('dawn','gates')-.2],['night',tR0+.3],['pack',tE-.2]],[['sleep',0],['pack',T_.dawn-.6],['out',n('dawn','gates')-.2],['night',tR0+.3],['pack',tE-.2]],[['night',0],['pack',T_.dawn-.6],['out',n('dawn','gates')-.2],['crowd',T_.why-1],['night',tR0+.3],['fest',tE-.2]]];
const bit=SIM.v.sick.inf.filter(x=>x[0]==23&&x[1]==-2).map(x=>x[2]);
// out of the gate at sunrise: one by one, then a loose half circle on the road, looking at the light
const go0=n('dawn','gates')+.1,spot=(v,j)=>{const N=alive[v].length,c=v==G?9:8,r=Math.floor(j/c),q=j%c,m=Math.min(c,N-r*c);return[(q-(m-1)/2)*1.75+.3*Math.sin(j*2.3),47.5-r*1.75+.3*Math.cos(j*1.7)]};
const S0=[T_.out1,T_.out2,T_.out3].map(x=>x-1.9),outP=(v,j,t)=>{const e=spot(v,j),p0=[(j%3-1)*1.2,27-j*1.05],u=Math.max(0,t-S0[v]-j*.06)*(v==G?6.6:5.6),pt=[p0,[(j%3-1)*1.3,35],e];let d=u;for(let q=1;q<3;q++){const l=Math.hypot(pt[q][0]-pt[q-1][0],pt[q][1]-pt[q-1][1]);if(d<l){const f=d/l;return[mix(pt[q-1][0],pt[q][0],f),mix(pt[q-1][1],pt[q][1],f),Math.atan2(pt[q][1]-pt[q-1][1],pt[q][0]-pt[q-1][0]),u>0?1:0]}d-=l}return[e[0],e[1],PI/2+.2*Math.sin(j),d>1.5&&j%4==0?3:0]};
F.actor=(v,i,t,md,s)=>{
 if(md=='pack'||md=='out'){if(t>tE-.3){return base(v,i,t,'crowd',0)&&s!=4?base(v,i,t,'day',0):null}const j=alive[v].indexOf(i);if(j<0)return null;const p=outP(v,j,md=='pack'?0:t);return p}
 if(md=='fest'){if(s==4)return null;if(i==HER)return[her[0]+2.7*Math.cos(hA),her[1]+2.7*Math.sin(hA),hA+PI*.0+.5,t>n('end','one')?3:0];const j=alive[G].filter(x=>x!=HER).indexOf(i),sd=j%2?1:-1,q=Math.floor(j/2),a=hA+sd*(.95+(q%6)*.36),r=2.5+Math.floor(q/6)*1.75+(q%2)*.7,x=her[0]+2.7*Math.cos(hA)+r*Math.cos(a),y=her[1]+2.7*Math.sin(hA)+r*Math.sin(a);return[x,y,a+PI,j%5==0?3:0]}
 if(s==4)return undefined;
 if(v==R&&i==BOY&&t>T_.gold&&t<T_.dawn-.4){const d=door(0,3);return[d[0],d[1],.62,t>n('boy','boy')+.6&&t<n('boy','day')+.9?3:0]}
 if(v==R&&t>tN&&t<T_.blue-.3){const j=bit.indexOf(i);if(j>=0){const u=k(t,n('red','twenty',1)-.5+j*.07,1.1),a=-PI/2+(j-10.5)*.17,r=mix(6,15+(j%3)*2,u);return[r*Math.sin((j-10.5)*.17),29-r*.95*Math.cos((j-10.5)*.17),-PI/2+(j-10.5)*.05,u>.02&&u<.98?1:u>.9?4:3]}}
 if(v==G&&i==HER&&(t>tF-.4&&t<T_.thousand||t>T_.why-.9&&t<tR0)){const u=k(t,n('found','she')-.4,.5);return[her[0]+2.7*Math.cos(hA),her[1]+2.7*Math.sin(hA),hA+.4,u>.5&&t<T_.gone?3:0]}
 if(v==G&&t>tR0+.4&&t<T_.thousand&&s!=2&&SIM.role[i]=='home'&&h1(i,11)>=.5&&h1(i,11)<.8){const r_=23.4,a=h1(i,12)*2*PI+(i%2?1:-1)*t*1.2/r_;return[r_*Math.cos(a),r_*Math.sin(a),a+(i%2?1:-1)*PI/2,1]}
};
F.walkers=t=>{const o=[];if(t>tN-.4&&t<T_.blue-.2)for(let j=0;j<24;j++){const u=cl((t-tN+.4-h1(j,2)*1.6)*4.4,0,20+7*h1(j,5)),p=L(R,(h1(j,3)-.5)*6*(1+u*.09),44-u);o.push([p[0],p[1],M.hdg(R,-PI/2+(h1(j,4)-.5)*.5),1.2])}return o};
F.gate=(v,t)=>Math.max(v==R?k(t,tN-.5,.3)*(1-k(t,T_.blue-.3,.4)):0,k(t,n('dawn','three')-.3+v*.12,1.1)*(1-k(t,tR0+.2,.5)),k(t,tE-.3,.1));
F.attack=(v,t)=>(v==R?k(t,.6,5.5,sm)*(1-k(t,T_.gold-.4,.5)):v==B?k(t,T_.blue-2,2.6,sm)*(1-k(t,T_.gold-.2,.5)):.5*k(t,1,5,sm)*(1-k(t,T_.boy,.6)))*(1-k(t,T_.dawn,.5));
F.lurk=t=>t<T_.dawn+2?1-k(t,n('dawn','forest')-.6,1.6):k(t,tR0+.8,.5)*(1-k(t,tE-.3,.2));
F.mark=(v,i,t,s)=>{if(t>n('dawn','sun')&&t<T_.count-.2)return 0;if(t>T_.count-.3&&t<tR0){if(v!=G)return s==3?.7:0;return nev.includes(i)?(t>n('free','fifteen')-.2?1:0):.55}if(t>tE)return i==HER?1:0;if(s==0)return 0;return s==3?.9:.95};
F.look=(v,i,t,s)=>t>T_.count-.3&&t<tR0&&v==G&&nev.includes(i)||t>tE?9:s;
F.lit=(v,t)=>t>T_.boy-.6&&t<T_.dawn-.2&&v==R?1:1;const homeFull=(v,h,d)=>{let c=0;for(let m=0;m<4;m++)if(st(v,h+m*25,d)!=4)c++;return c};F.litH=(v,h,t)=>t>tR0&&t<tG0?1:v==R&&t>T_.boy-.6&&t<T_.dawn?(h==0?2.2:0):v==B&&t<T_.dawn?(homeFull(v,h,day(t))>1&&h1(h,8)>k(t,n('blue','last')-.4,1.4)?1:0):homeFull(v,h,day(t))>1?1:0;
F.labOn=(v,t)=>t>tR0+.5&&t<tG1?1:t>tE-.3?1:0;
const rev=[n('out1','sixteen')-.1,n('out2','nineteen')-.1,n('out3','thirty')-.1];F.hid=(v,t)=>t<T_.red-.2||t>T_.boy-.3&&t<rev[v]||t>T_.thousand-.4;F.showSick=t=>t<T_.dawn||t>tR0+.3;F.noDose=t=>!(t>tR0+1.4&&t<tG1);F.spoil=()=>0;F.hudOut=T_.thousand-.3;F.trader=()=>null;
F.birds=t=>k(t,n('dawn','sun')-.2,1.2)*(1-k(t,tR0,.5))+k(t,tE-.2,.4);
// paper lanterns, one for every person lost, rise at sunrise
F.lanterns=t=>{const t0=T_.out2+1.2;if(t<t0||t>tR0+.3)return;for(let v=0;v<3;v++)for(let i=0;i<lost[v];i++){const u=(t-(v==B?t0:t0+3.2)-h1(i,31+v)*4.2);if(u<=0)continue;const a=h1(i,32+v)*2*PI,r=33*Math.sqrt(h1(i,33+v)),p=L(v,r*Math.cos(a)+u*.55+Math.sin(t*.6+i)*.8,r*Math.sin(a)+Math.cos(t*.5+i)*.8),y=4.5+u*(2.3+1.1*h1(i,34));M.lantern(p[0],y,p[1],cl(u*2)*(.85+.3*h1(i,35)),t*.3+i)}};
F.fires=t=>{const o=[];if(t<T_.gold-.3)for(const[v,t0,t1]of[[R,.8,tN],[B,T_.blue-.4,T_.gold-.4]]){if(t<t0||t>t1)continue;const N=v==R?9:26;for(let i=0;i<N;i++){const u=((t-t0)*.9+h1(i,81+v))%1.15;if(u>1)continue;const a=PI/2+(h1(i,82)-.5)*1.5,r1=44+16*h1(i,83+Math.floor((t-t0)*.9+h1(i,81+v))),p=L(v,34*Math.cos(a),34*Math.sin(a)),q=L(v,r1*Math.cos(a),r1*Math.sin(a));o.push([mix(p[0],q[0],u),mix(11,5,u)+15*u*(1-u),mix(p[1],q[1],u),u>.92?6:1.6,1.1])}}
 if(t>T_.boy-.6&&t<T_.dawn){const d=door(0,3),p=L(R,d[0]+1.5,d[1]-.3);o.push([p[0],4.7,p[1],7.6,.9])}return o};
F.keyl=t=>{const at=(v,u,w,y,i,c)=>{const p=L(v,u,w);return[p[0],3.8+y,p[1],i,c]};if(t<T_.red)return null;
 if(t<T_.blue)return at(R,0,41,6,220*k(t,T_.red-.1,.6)*(1-k(t,T_.blue-.4,.3)));if(t<T_.gold-.2)return at(B,16,35,8,170*(1-k(t,n('blue','behind'),.6)));if(t<T_.boy-.3)return at(G,6,3,5,150);
 if(t<T_.dawn)return at(R,bd[0]+1.9,bd[1]+1.2,2.5,52*k(t,n('boy','light')-.2,.8)*(1-k(t,T_.dawn-.4,.4)));if(t>tF&&t<T_.thousand-.4)return at(G,her[0]+5.0*Math.cos(hA)+1.6,her[1]+5.0*Math.sin(hA),3.2,150*(1-k(t,n('gone','eighteen')-1.4,.8)));
 if(t>tE)return at(G,her[0]+5.4*Math.cos(hA),her[1]+5.4*Math.sin(hA),5,60,[1,.84,.6]);return null};
F.stage=t=>{M.VIAL.forEach(q=>q.visible=false);const pv=(v,p,s=1.4)=>{const q=M.VIAL[v],w=L(v,p[0],p[1]);q.visible=true;q.position.set(w[0],3.8+p[2],w[1]);q.rotation.set(0,window.TT*1.6,0);q.scale.setScalar(s)};
 const h=[her[0]+2.7*Math.cos(hA),her[1]+2.7*Math.sin(hA)];if(t>tF+.3&&t<tG0+.9){const u=k(t,n('found','flower')-.6,1.0),e=k(t,tG0+.1,.7);pv(G,[mix(0,h[0],u),mix(LB[1]+4.6,h[1],u),mix(5,5.0,u)+1.6*Math.sin(u*PI)+.12*Math.sin(t*2.4)+7*e],1.25*(1-e)+.01)}
 if(t>T_.count-.1&&t<T_.why-.6)pv(G,[0,LB[1]+4.6,-20],.01)};
const bd=door(0,3),H=[her[0]+2.3*Math.cos(hA),her[1]+2.3*Math.sin(hA)];
F.CK=[[0,20,30,58,40,430],[1.2,10,24,48,42,380],[n('open','doses')-.2,0,0,24,46,300],[n('open','hundred'),-24,30,70,44,230],[B_('open')+.1,-46,38,96,42,170],
ck(T_.red+.3,R,0,30,120,44,90),ck(n('red','three')-.1,R,14,32,92,38,34,2.6),ck(n('red','left')+.1,R,12,32.5,84,36,27,2.8),ck(tN,R,0,37,134,40,44),ck(n('red','twenty',1)+.2,R,0,28,150,46,40),ck(B_('red')+.4,R,0,25,164,48,56),
ck(T_.blue+.25,B,0,36,-150,42,76),ck(n('blue','nineteen')+.2,B,12,33,-160,36,34,2.6),ck(n('blue','night')+.2,B,19,29.5,-140,34,28,3),ck(n('blue','behind')+.1,B,2,14,-104,48,64),ck(n('blue','last'),B,0,2,-84,50,82),ck(B_('blue')+.4,B,0,0,-66,52,96),
ck(T_.gold+.3,G,2,4,40,46,84),ck(n('gold','market')-.1,G,4,2,20,40,44),ck(n('gold','open')+.1,G,7.6,3.6,-6,36,27),ck(n('gold','long')+.2,G,8.4,1.2,-26,36,24),ck(B_('gold')+.4,G,6,0,-40,42,40),
ck(T_.boy+.2,R,0,4,160,52,100),ck(n('boy','light')+.1,R,bd[0]+3,bd[1]-3,170,46,46),ck(n('boy','boy')+.2,R,bd[0],bd[1],180,38,14),ck(B_('boy')+.45,R,bd[0],bd[1],188,36,11.5),
[T_.dawn+.4,0,10,96,30,260],[n('dawn','sun')+.6,0,0,74,33,330],[n('dawn','forest')+.2,0,-4,52,40,420],[n('dawn','gates')-.1,0,4,30,46,500],ck(n('dawn','open')+.9,R,0,38,80,46,60),
ck(n('out1','sixteen')+.2,R,0,43,66,42,34,-3.7),ck(B_('out1')+.45,R,0,45,52,40,27,-3.0),ck(T_.out2+.05,B,0,42,-64,44,44,-4.8),ck(n('out2','single')+.1,B,0,45,-46,40,27,-3.0),ck(n('out2','wall')+.1,B,0,36,-70,44,64,-7.0),ck(B_('out2')+.4,B,0,6,-90,50,116),
ck(n('out3','thirty')+.0,G,0,42,64,44,50,-5.5),ck(B_('out3')+.75,G,0,44,46,41,31,-3.4),
[T_.count+.5,20,10,24,44,430],[B_('count')+.4,10,4,40,46,470],ck(n('free','twenty')+.1,G,0,40,-50,46,60),ck(n('free','fifteen')+.1,G,0,44,-62,42,32,-3.5),ck(B_('free')+.3,G,0,44.5,-74,40,27,-3.5),
ck(T_.why+.4,G,1,2,-10,48,70),ck(n('why','protect')+.2,G,H[0],H[1],-24,42,32),ck(n('why','cuts')+.3,G,2,0,-6,54,88),ck(B_('why')+.4,G,0,0,14,56,96),
[tR0-.2,0,0,30,48,480],[tR0+1.6,0,2,110,50,520],[n('rewind','one',1)+.3,0,4,150,48,470],[B_('rewind')+.1,0,-10,170,48,430],
ck(tF+.7,G,0,-2,186,44,84),ck(n('found','flower')-.1,G,H[0],H[1]-1,196,42,34),ck(n('found','market')+.2,G,H[0],H[1],206,36,17.5),ck(B_('found')+.3,G,H[0],H[1],216,34,14.5),
ck(tG0+.4,G,H[0],H[1],222,38,20),ck(n('gone','eighteen')-.2,G,0,0,250,50,92),ck(B_('gone')+.5,G,0,0,266,52,104),
[T_.thousand+.4,0,6,300,50,520],[B_('thousand')+.5,0,6,336,50,560],
ck(tE+.1,G,0,8,330,46,110),ck(n('end','sickest')+.1,G,1,6,286,44,74),ck(n('end','one')-.2,G,H[0],H[1]-.2,222,40,24),ck(n('end','everybody')+.2,G,H[0],H[1]-.2,206,37,17),ck(B_('end')+.7,G,1,4,192,46,52),[DU-.9,0,6,160,46,420],[DU+1,0,6,152,46,520]];
const C3=v=>M.VCEN[v],pinV=(v,q,s=NAME[v],h=16,dy=-150,fs=60)=>{const c=C3(v);tag(s,M.pj(c[0],h,c[1]),0,dy,q,VC[v],fs)};
const hp=()=>M.pj(...(p=>[p[0],p[1],p[2]])(POS[G][HER]));
F.under=(t,lt)=>{let q;
 // the sun itself, a soft wash of gold from the horizon
 q=k(t,n('dawn','sun')-.8,1.6)*(1-k(t,T_.why,1.2))+k(t,tE,.6);if(q>.01){const gx=X.createLinearGradient(0,0,760,1100);gx.addColorStop(0,'rgba(255,205,140,.20)');gx.addColorStop(.5,'rgba(255,180,120,.06)');gx.addColorStop(1,'rgba(255,170,110,0)');X.globalCompositeOperation='lighter';X.globalAlpha=q*.8;X.fillStyle=gx;X.fillRect(0,0,1080,1920);for(let i=0;i<5;i++){const a=.62+i*.15+.02*Math.sin(t*.25+i*2);for(let e=0;e<6;e++){const w=(.012+.010*e)*(1+.4*Math.sin(i*2.1));X.globalAlpha=q*.0075*(1+.35*Math.sin(t*.6+i*1.9));X.fillStyle='#ffe2b0';X.beginPath();X.moveTo(-60,-60);X.lineTo(-60+2500*Math.cos(a-w),-60+2500*Math.sin(a-w));X.lineTo(-60+2500*Math.cos(a+w),-60+2500*Math.sin(a+w));X.fill()}}X.globalAlpha=1;X.globalCompositeOperation='source-over'}
 // her lines, cut one by one
 q=g(t,T_.why+.1,tR0-.1);if(q>0){const p=hp(),L_=SIM.her,c0=n('why','cuts')-.1;X.lineCap='round';const P_=POS[G].map(x=>M.pj(x[0],x[1],x[2]));const seen={};let j=0;for(const[d,o]of L_){if(seen[o])continue;seen[o]=1;const e=P_[o],ap=k(t,T_.why+.1+j*.02,.35),ct=k(t,c0+j*.016,.22),mx=(p[0]+e[0])/2,my=(p[1]+e[1])/2-Math.hypot(p[0]-e[0],p[1]-e[1])*.2;j++;const S=(a,b,c,l,al)=>{X.globalAlpha=al*q;X.strokeStyle=c;X.lineWidth=l;X.beginPath();for(let i=0;i<=12;i++){const s=mix(a,b,i/12),x=(1-s)*(1-s)*p[0]+2*s*(1-s)*mx+s*s*e[0],y=(1-s)*(1-s)*p[1]+2*s*(1-s)*my+s*s*e[1];i?X.lineTo(x,y):X.moveTo(x,y)}X.stroke()};if(ct<.02)S(0,ap,'#a8ff70',2.6,.8);else{const m=.5*(1-ct*.94);S(0,m,'#7ff5e4',2.8,.75*(1-ct*.5));S(1-m*.6,1,'#7ff5e4',2.4,.5*(1-ct*.7))}}X.globalAlpha=1;glow(p[0],p[1],120,'#7ff5e4aa',.5*q)}
 q=g(t,tR0+.2,tF-.2);if(q>0)for(const v of[R,B,G])web(v,Math.max(1,day(t)),q,{meets:.05,w:.6});
 q=g(t,n('gone','eighteen')-1.1,T_.thousand-.3);if(q>0)web(G,day(t),q,{meets:.04,w:.8});
 // at the end, warm lines run from her to everyone
 q=g(t,n('end','one')-.1,DU+9);if(q>0){const p=hp();X.globalCompositeOperation='lighter';alive[G].forEach((o,j)=>{if(o==HER)return;const e=M.pj(...POS[G][o].slice(0,3)),z=k(t,n('end','one')+.1+j*.035,.5);if(z<=0)return;const mx=(p[0]+e[0])/2,my=(p[1]+e[1])/2-Math.hypot(p[0]-e[0],p[1]-e[1])*.24;for(const[l,c,a]of[[8,'#ffb84a',.14],[2.8,'#ffe6a8',.75]]){X.globalAlpha=a*q;X.strokeStyle=c;X.lineWidth=l;X.beginPath();for(let i=0;i<=12;i++){const s=z*i/12,x=(1-s)*(1-s)*p[0]+2*s*(1-s)*mx+s*s*e[0],y=(1-s)*(1-s)*p[1]+2*s*(1-s)*my+s*s*e[1];i?X.lineTo(x,y):X.moveTo(x,y)}X.stroke()}});X.globalAlpha=1;X.globalCompositeOperation='source-over'}
};
const man=(x,y,s,c,o=1)=>{X.globalAlpha=o;X.fillStyle=c;X.beginPath();X.arc(x,y-s*.36,s*.21,0,7);X.fill();X.beginPath();X.roundRect(x-s*.24,y-s*.11,s*.48,s*.52,s*.16);X.fill();X.globalAlpha=1};
const rowOf=(nD,nP,v,y,q,t,t0,t1)=>{txt(NAME[v],112,y-52,44,VC[v],'left','B',q);txt('DOSES',112,y+2,31,'#a9c4be','left','B',q);txt('SAVED',112,y+68,31,'#a9c4be','left','B',q);const a=k(t,t0,.7,lin),b=k(t,t1,.7,lin),st_=v==G?18.6:30;for(let i=0;i<nD;i++)if(i<nD*a)vial(232+i*st_,y+4,34,CY,q);for(let i=0;i<nP;i++)if(i<nP*b)man(232+i*st_,y+68,42,v==G&&i>=nD?GO:VC[v],q);txt(String(Math.round(nD*a)),968,y+2,50,CY,'right','B',q*cl(a*4));txt(String(Math.round(nP*b)),968,y+68,56,WH,'right','B',q*cl(b*4))};
F.draw=(t,lt)=>{let q;
 bigN('9','NIGHTS LEFT',560,pop(t,n('open','nine')-.1)*(1-k(t,n('open','more')-.15,.2)),AM,320);chip('NO MORE DOSES',540,430,pop(t,n('open','more'))*(1-k(t,n('open','one')-.2,.2)),{fs:76,c:RD});bigN('167','OUTSIDE THE WALLS',560,pop(t,n('open','hundred')-.1)*(1-k(t,T_.red-.3,.25)),GN,320);
 bigN('3','GUARDS LEFT IN RED',560,pop(t,n('red','three')-.05)*(1-k(t,tN-.1,.2)),RD,320);bigN('22','BITTEN IN ONE NIGHT',560,pop(t,n('red','twenty',1)-.05)*(1-k(t,T_.blue-.3,.25)),RD,320);
 chip('19 GUARDS, STILL STANDING',540,430,pop(t,n('blue','nineteen')-.05)*(1-k(t,n('blue','behind')-.1,.25)),{fs:60,c:BL});chip('THE LAST WINDOWS',540,430,pop(t,n('blue','last')-.05)*(1-k(t,T_.gold-.3,.25)),{fs:64,c:'#a9b4ff'});
 chip('THE MARKET STAYS OPEN',540,430,pop(t,n('gold','market')-.05)*(1-k(t,T_.boy-.4,.25)),{fs:64,c:GO});
 tag('THE BOY FROM DAY 5',M.pj(...(p=>[p[0],p[1]+.9,p[2]])(POS[R][BOY])),0,-260,g(t,n('boy','boy')-.1,T_.dawn-.3),CY,54);
 bigN('30','THE LAST MORNING',560,pop(t,T_.dawn+.1)*(1-k(t,n('dawn','forest')-.2,.25)),AM,340);
 bigN('16','ALIVE IN RED',1070,pop(t,rev[R])*(1-k(t,T_.out2-.35,.2)),RD,340);bigN('19','ALIVE IN BLUE',1070,pop(t,rev[B])*(1-k(t,n('out2','they')-.1,.2)),BL,340);chip('EVERY ONE IS A GUARD',540,430,pop(t,n('out2','they')+.05)*(1-k(t,T_.out3-.3,.2)),{fs:66,c:BL});bigN('35','ALIVE IN GOLD',1070,pop(t,rev[G])*(1-k(t,T_.count-.25,.2)),GO,380);
 q=g(t,T_.count,n('free','fifteen')-.3);if(q>0){panel(76,880,928,520,q);rowOf(16,16,R,978,q,t,n('count','sixteen')-.1,n('count','saved')+.1);rowOf(19,19,B,1144,q,t,n('count','nineteen')-.1,n('count','saved',1)+.1);rowOf(20,35,G,1310,q,t,n('free','twenty')-.1,n('free','saved')+.1)}
 bigN('15','NEVER GOT A DOSE',1070,pop(t,n('free','fifteen')-.05)*(1-k(t,T_.why-.3,.25)),GO,360);
 chip('ONE DOSE',540,430,pop(t,n('why','one'))*(1-k(t,n('why','cuts')-.15,.2)),{fs:76,c:CY});chip('EVERY LINE, CUT',540,430,pop(t,n('why','cuts'))*(1-k(t,tR0-.4,.25)),{fs:76,c:CY});
 // what each of Gold's doses was worth
 q=g(t,n('rewind','took')-.2,n('found','flower')-.3);if(q>0){panel(70,860,940,560,q);txt("GOLD: LIVES LOST WITHOUT EACH DOSE",540,914,42,WH,'center','B',q);const x0=112,w=858/20;for(let v=0;v<=15;v+=5){const y=1330-v*20.5;line([[x0,y],[x0+858,y]],'#ffffff',1.2,.13*q);txt(String(v),x0-12,y,22,'#9fb6b0','right','B',q)}SIM.worth.forEach(([d,c,v],i)=>{const z=k(t,n('rewind','took')+i*.105,.35,out),hot=d==4&&t>tF-.1,y=v*20.5*z;X.globalAlpha=q*(hot||t<tF?1:.5);X.fillStyle=hot?CY:GO;X.beginPath();X.roundRect(x0+i*w+5,1330-Math.max(y,3),w-10,Math.max(y,3),5);X.fill();X.globalAlpha=1;txt(String(d),x0+i*w+w/2,1356,23,hot?CY:'#9fb6b0','center','B',q);if(hot)txt('18',x0+i*w+w/2,1330-y-26,44,CY,'center','B',q)});txt('DAY THE DOSE WAS GIVEN',540,1392,26,'#9fb6b0','center','B',q)}
 tag('THE FLOWER SELLER',M.pj(...(p=>[p[0],p[1]+1.2,p[2]])(POS[G][HER])),0,-290,g(t,n('found','flower')+.1,T_.gone-.1),CY,58);chip('PERFECTLY HEALTHY',540,1240,pop(t,n('found','she')+.1)*(1-k(t,T_.gone-.2,.2)),{fs:60,c:CY});
 chip('WITHOUT HER DOSE',540,430,pop(t,tG0+.2)*(1-k(t,n('gone','eighteen')-.15,.2)),{fs:70,c:RD});q=pop(t,n('gone','eighteen')-.05)*(1-k(t,T_.thousand-.3,.25));bigN('−18','PEOPLE, FROM ONE DOSE',560,q,RD,360);if(q>.02){panel(290,1130,500,180,cl(q));txt('35',400,1222,120,GO,'center','B',cl(q));txt('17',690,1222,120,RD,'center','B',cl(q)*k(t,tG1,.3));arrow([490,1222],[590,1222],WH,cl(q),8)}
 // a thousand outbreaks, each a square in the winner's colour
 q=g(t,T_.thousand+.05,tE-.35);if(q>0){panel(56,470,968,930,q);txt('1,000 NEW OUTBREAKS',540,532,56,WH,'center','B',q);const tb=n('thousand','fifteen'),tr=n('thousand','hundred')-.15,tg=n('thousand','gold')+.2,cB=k(t,tb-.25,.4),cR=k(t,tr-.25,.6),cG=k(t,tg-.1,1.5,lin),base_=k(t,T_.thousand+.2,1.1,lin);const cs={r:0,b:0,g:0,t:0};for(let i=0;i<1000;i++){const c=SIM.win[i],m=cs[c]++,on=c=='b'?cB:c=='r'?cR>m/142:c=='g'?cG>m/814:cG>.95;X.globalAlpha=q*(i<base_*1000?1:0);X.fillStyle=on?(c=='b'?BL:c=='r'?RD:c=='g'?GO:'#8fa39e'):'rgba(255,255,255,.12)';X.fillRect(94+(i%40)*22.4,584+Math.floor(i/40)*22.4,18.6,18.6)}X.globalAlpha=1;[[B,15,tb],[R,142,tr],[G,814,tg+.9]].forEach(([v,c,a],i)=>{const z=pop(t,a),x=230+i*310;if(z>.01){txt(NAME[v],x,1200,42,VC[v],'center','B',q*cl(z));X.save();X.translate(x,1280);X.scale(z,z);txt(String(c),0,0,v==G?128:92,WH,'center','B',q);X.restore()}});txt('29 TIES',540,1366,28,'#9fb6b0','center','B',q*k(t,tg+1.4,.4))}
 chip('NOT THE SICKEST',540,430,pop(t,n('end','sickest')-.1)*(1-k(t,n('end','strongest')-.2,.2)),{fs:72,c:RD});chip('NOT THE STRONGEST',540,430,pop(t,n('end','strongest')-.1)*(1-k(t,n('end','one')-.35,.2)),{fs:72,c:BL});chip('THE ONE WHO KNEW EVERYBODY',540,430,pop(t,n('end','everybody')-.3)*(1-k(t,DU-1.6,.4)),{fs:58,c:GO})
};
go();
