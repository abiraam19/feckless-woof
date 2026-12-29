import{T,G,P,seed,rn,rr,pick,sheet,led,poly,strip,cave,stone,wave,ridge,fish,grass,bird,mv,op,clip,cam,lab,W,H}from'./film-paper.js';const M=70;
export default E=>{seed(9);G.uKey.value=.42;G.uAmb.value=.12;G.uAmbC.value.set('#9fc0ff');
led(0,540,430,480,.62,'#a9c8ff',-3);led(1,540,1230,520,.62,'#ffa04a',-2);led(2,540,1500,420,.35,'#ff9d42',0);led(3,540,1770,400,.32,'#8fb4ff',-3);
// ---------- blueprint
const ink='#eaf2ff',ink2='#eaf2ff99',mono=(x,s,a,b,f=22,al='center',c=ink)=>{x.font=`500 ${f}px M`;x.textAlign=al;x.textBaseline='middle';x.fillStyle=c;x.fillText(s,a,b)};
const ln=(x,p,w=2,c=ink,d=[])=>{x.strokeStyle=c;x.lineWidth=w;x.setLineDash(d);x.beginPath();p.forEach((q,i)=>i?x.lineTo(...q):x.moveTo(...q));x.stroke();x.setLineDash([])};
const dim=(x,x0,x1,y,s,u=0)=>{ln(x,[[x0,y],[x1,y]],1.6);for(const[a,d]of[[x0,1],[x1,-1]]){poly(x,[[a,y],[a+13*d,y-5],[a+13*d,y+5]],ink);ln(x,[[a,y-14],[a,y+14]],1.4)}const w=s.length*12+22;x.fillStyle='#143f8c';x.fillRect((x0+x1)/2-w/2,y-15,w,30);mono(x,s,(x0+x1)/2,y+1,21)};
const tubes=[[1.1,11.4],[13.2,2.4],[16.3,11.4],[28.8,5.6],[35.2,5.6]];
const outer=(x,cx,by,m,s=1)=>{const w=42*m*s,h=9.1*m*s,c=1*m*s,a=cx-w/2,b=by-h;x.beginPath();x.moveTo(a+c,b);x.lineTo(a+w-c,b);x.lineTo(a+w,b+c*.8);x.lineTo(a+w,by);x.lineTo(a,by);x.lineTo(a,b+c*.8);x.closePath()};
const inner=(x,cx,by,m,[l,w],g=0)=>{const a=cx-21*m+l*m-g,t=by-7.95*m-g,B=by-1.5*m+g,r=a+w*m+2*g,c=(w>4?1.5:.4)*m;x.beginPath();x.moveTo(a+c,t);x.lineTo(r-c,t);x.lineTo(r,t+c*.62);x.lineTo(r,B);x.lineTo(a,B);x.lineTo(a,t+c*.62);x.closePath()};
sheet(-4,x=>{const g=x.createLinearGradient(0,0,0,H);g.addColorStop(0,'#1b4fa8');g.addColorStop(1,'#123a80');x.fillStyle=g;x.fillRect(-M,-M,W+2*M,H+2*M);
 for(let i=-60;i<=W+60;i+=20)ln(x,[[i,-M],[i,H+M]],i%100==0?1.2:.6,i%100==0?'#cfe0ff40':'#cfe0ff22');for(let i=-60;i<=H+60;i+=20)ln(x,[[-M,i],[W+M,i]],i%100==0?1.2:.6,i%100==0?'#cfe0ff40':'#cfe0ff22');
},{tr:.62,cast:0,rimK:0});
const pm=896/217,px=92,py=300,ph=42*pm,sy=py+ph+82,sh=9.1*pm;const bF=sheet(-3.95,x=>{ ln(x,[[44,120],[1036,120],[1036,902],[44,902],[44,120]],3);ln(x,[[54,130],[1026,130],[1026,892],[54,892],[54,130]],1);
 mono(x,'FEHMARNBELT TUNNEL',76,164,34,'left');mono(x,'STANDARD PIECE  ·  79 OF THE 89',76,202,21,'left',ink2);ln(x,[[54,230],[1026,230]],1.4);ln(x,[[790,130],[790,230]],1.4);mono(x,'73,500 T',908,166,30);mono(x,'WEIGHT',908,204,18,'center',ink2);
},{tr:.62,cast:0,recv:0,flat:0,rimK:0,th:0,box:[20,100,1060,920]});
const bP=sheet(-3.95,x=>{ // plan from above: 217 m, nine segments
 mono(x,'FROM ABOVE',92,268,18,'left',ink2);ln(x,[[px,py],[px+896,py],[px+896,py+ph],[px,py+ph],[px,py]],3);
 for(let i=1;i<9;i++)ln(x,[[px+i*896/9,py],[px+i*896/9,py+ph]],1.6,ink,[9,6]);for(const[l,w]of tubes)for(const k of[l,l+w])ln(x,[[px,py+k*pm],[px+896,py+k*pm]],.9,ink2,[3,5]);
 for(let i=0;i<9;i++){const a=px+(i+.5)*896/9;x.fillStyle='#143f8c';x.beginPath();x.arc(a,py+ph/2,19,0,7);x.fill();x.strokeStyle=ink;x.lineWidth=1.6;x.stroke();mono(x,''+(i+1),a,py+ph/2+1,21)}
 dim(x,px,px+896,py+ph+36,'712 FT  (217 M)');
},{tr:.62,cast:0,recv:0,flat:0,rimK:0,th:0,box:[70,250,1010,530]});
const bS=sheet(-3.95,x=>{ // side
 ln(x,[[px,sy],[px+896,sy],[px+896,sy+sh],[px,sy+sh],[px,sy]],2.6);for(let i=1;i<9;i++)ln(x,[[px+i*896/9,sy],[px+i*896/9,sy+sh]],1.4);mono(x,'FROM THE SIDE',92,sy+sh+22,18,'left',ink2);
},{tr:.62,cast:0,recv:0,flat:0,rimK:0,th:0,box:[70,530,1010,640]});
const bC=sheet(-3.95,x=>{ // section
 const m=896/42,cy=866;mono(x,'END VIEW, LOOKING NORTH',988,sy+sh+22,18,'right',ink2);x.strokeStyle=ink;x.save();outer(x,540,cy-24,m*.86);x.clip();for(let i=-400;i<1500;i+=11)ln(x,[[i,cy+10],[i+240,cy-230]],.8,'#eaf2ff66');x.restore();x.globalCompositeOperation='source-over';for(const t of tubes){inner(x,540,cy-24,m*.86,t);x.fillStyle='#174697';x.fill();x.strokeStyle=ink;x.lineWidth=2.2;x.stroke()}outer(x,540,cy-24,m*.86);x.lineWidth=3.4;x.strokeStyle=ink;x.stroke();
 dim(x,540-21*m*.86,540+21*m*.86,cy+14,'138 FT  (42 M)');const rx=540+21*m*.86+34,t0=cy-24-9.1*m*.86;ln(x,[[rx,t0],[rx,cy-24]],1.6);ln(x,[[rx-10,t0],[rx+10,t0]],1.4);ln(x,[[rx-10,cy-24],[rx+10,cy-24]],1.4);mono(x,'30 FT',rx+4,t0-18,20);
 ['ROAD','','ROAD','RAIL','RAIL'].forEach((s,i)=>s&&mono(x,s,540+(-21+tubes[i][0]+tubes[i][1]/2)*m*.86,cy-24-4.6*m*.86,i>2?21:26));
},{tr:.62,cast:0,recv:0,flat:0,rimK:0,th:0,box:[90,560,1060,900]});
const bY=sheet(-3.95,x=>{ // same length as two football fields
 const fy=1668,fm=896/217,fw=109.7*fm;mono(x,'TWO FOOTBALL FIELDS, SAME SCALE AS "FROM ABOVE"',92,fy-26,20,'left',ink2);for(let k=0;k<2;k++){const a=px+k*(fw-5),h=48.8*fm;x.fillStyle='#8fd0a02e';x.fillRect(a,fy,fw,h);ln(x,[[a,fy],[a+fw,fy],[a+fw,fy+h],[a,fy+h],[a,fy]],2.6);for(let j=0;j<=20;j++){const X=a+9.14*fm+j*4.572*fm;ln(x,[[X,fy],[X,fy+h]],j%2?.8:1.6,j%2?ink2:ink)}for(let j=1;j<10;j++)mono(x,''+(j<6?j*10:100-j*10),a+9.14*fm+j*9.144*fm,fy+h-24,17);for(let j=0;j<100;j++)for(const v of[.38,.62])ln(x,[[a+9.14*fm+j*.9144*fm,fy+h*v-2],[a+9.14*fm+j*.9144*fm,fy+h*v+2]],.8,ink2)}
},{tr:.62,cast:0,recv:0,flat:0,rimK:0,th:0,box:[70,1620,1010,1890]});

// folded creases: soft light and dark bands
sheet(-3.9,x=>{for(const[a,b,c,d]of[[360,-M,360,H+M],[720,-M,720,H+M],[-M,480,W+M,480],[-M,960,W+M,960],[-M,1440,W+M,1440]]){const v=a==c,g=v?x.createLinearGradient(a-15,0,a+15,0):x.createLinearGradient(0,b-15,0,b+15);g.addColorStop(0,'#00000000');g.addColorStop(.49,'#00000048');g.addColorStop(.5,'#ffffff1c');g.addColorStop(1,'#ffffff00');x.fillStyle=g;v?x.fillRect(a-15,-M,30,H+2*M):x.fillRect(-M,b-15,W+2*M,30)}},{tr:.2,cast:0,recv:0,flat:0,rimK:0,th:0});
// ---------- the piece, nine cut sheets deep
const m=23.6,cx=540,by=1396;
const seg=i=>{const s=1/(1+.0462*i);return{s,y:by-1147*(1-s)}}; // 24.1 m per segment, camera 522 m away and 49 m up
const sg=[];for(let i=8;i>=1;i--){const q=seg(i),c=new T.Color('#c9cfc9').lerp(new T.Color('#4a6480'),i/9).getStyle();sg[i]=sheet(-3.4+(8-i)*.24,x=>{outer(x,cx,q.y,m,q.s);x.fillStyle=c;x.fill();x.globalCompositeOperation='source-atop';for(let k=0;k<26;k++){x.fillStyle='#00000018';x.beginPath();x.arc(rr(60,1020),q.y-9.1*m*q.s+rr(8,34),rr(1.5,3),0,7);x.fill()}x.strokeStyle='#ffffff55';x.lineWidth=2;for(const k of[-.32,.02,.28]){x.beginPath();x.moveTo(cx+k*42*m*q.s,0);x.lineTo(cx+k*42*m*q.s,H);x.stroke()}},{grp:1,live:i==8,box:[20,840,1060,1440],tr:.14,th:5,rimK:1.1})}
// inside of the tubes: painted light
const X=u=>cx+(u-21)*m;const tb=by-1.5*m,tt=by-7.95*m;
const inn=sheet(-1.25,x=>{for(const t of tubes){inner(x,cx,by,m,t,5);x.fillStyle='#2a2018';x.fill()}},{box:[20,1150,1060,1440],grp:1,tr:.2,cast:0,gl:1.25,glow:x=>{tubes.forEach((t,i)=>{x.save();inner(x,cx,by,m,t,5);x.clip();const a=X(t[0]),w=t[1]*m,vx=a+w/2,vy=tb-2.6*m,g=x.createRadialGradient(vx,vy,3,vx,vy,w*.62+20);const C=i==1?['#7dffb0','#1f8a4c','#06311c']:i>2?['#fff0cf','#c98436','#3a1c08']:['#ffe9bd','#c97f30','#3a1c08'];C.forEach((c,k)=>g.addColorStop(k/2,c));x.fillStyle=g;x.fillRect(a-6,tt-6,w+12,tb-tt+12);
  if(i!=1){x.fillStyle='#17110c';poly(x,[[a-6,tb+6],[a+w+6,tb+6],[vx+w*.09,vy+6],[vx-w*.09,vy+6]],i>2?'#1b140e':'#120e0c');x.fillStyle='#fff';for(let k=0;k<6;k++){const u=k/6,f=1/(1+k*.8),y=vy+(tt-vy)*f;for(const d of[-.27,.27]){x.fillRect(vx+d*w*f-7*f,y+5*f,14*f,5*f)}}
   if(i<3){for(let k=0;k<5;k++){const f0=1/(1+k*.9),f1=1/(1.35+k*.9),d=i==0?.13:-.13;poly(x,[[vx+(d*w-2.5)*f0,vy+(tb-vy)*f0],[vx+(d*w+2.5)*f0,vy+(tb-vy)*f0],[vx+(d*w+2.5)*f1,vy+(tb-vy)*f1],[vx+(d*w-2.5)*f1,vy+(tb-vy)*f1]],'#fff')}const e=i==0?-.22:.22;poly(x,[[vx+e*w-2,tb],[vx+e*w+3,tb],[vx+e*w*.1+1,vy+8],[vx+e*w*.1,vy+8]],'#ffffffcc')}
   else{for(const d of[-.17,.17])poly(x,[[vx+d*w-2.5,tb],[vx+d*w+2.5,tb],[vx+d*w*.1+.6,vy+6],[vx+d*w*.1-.6,vy+6]],'#e8d9b8')}}x.restore()})}});
// cars, trains and a crew member, cut from paper
const car=(x,a,b,w,c,g='#0d1318')=>{const h=w*.74;x.fillStyle=c;x.beginPath();x.moveTo(a-w*.5,b-h*.1);x.lineTo(a-w*.5,b-h*.48);x.quadraticCurveTo(a-w*.46,b-h*.56,a-w*.38,b-h*.58);x.lineTo(a-w*.29,b-h*.95);x.quadraticCurveTo(a,b-h*1.06,a+w*.29,b-h*.95);x.lineTo(a+w*.38,b-h*.58);x.quadraticCurveTo(a+w*.46,b-h*.56,a+w*.5,b-h*.48);x.lineTo(a+w*.5,b-h*.1);x.closePath();x.fill();x.fillStyle='#0a0c0e';x.fillRect(a-w*.44,b-h*.14,w*.18,h*.14);x.fillRect(a+w*.26,b-h*.14,w*.18,h*.14);poly(x,[[a-w*.31,b-h*.58],[a-w*.24,b-h*.88],[a+w*.24,b-h*.88],[a+w*.31,b-h*.58]],g)};
const lorry=(x,a,b,w,c)=>{x.fillStyle=c;x.fillRect(a-w/2,b-w*1.42,w,w*1.3);x.fillStyle='#0a0c0e';x.fillRect(a-w*.44,b-w*.12,w*.2,w*.12);x.fillRect(a+w*.24,b-w*.12,w*.2,w*.12);x.fillStyle='#e9e2d2';x.fillRect(a-w*.42,b-w*1.05,w*.84,w*.9);poly(x,[[a-w*.36,b-w*.62],[a-w*.36,b-w*.98],[a+w*.36,b-w*.98],[a+w*.36,b-w*.62]],'#0d1318');x.fillStyle='#17202a';x.fillRect(a-w*.3,b-w*.5,w*.6,w*.16)};
const train=(x,a,b,w,front)=>{const h=w*1.32;x.fillStyle='#e9eef0';x.beginPath();x.moveTo(a-w*.5,b);x.lineTo(a-w*.5,b-h*.55);x.bezierCurveTo(a-w*.48,b-h*.98,a-w*.2,b-h,a,b-h);x.bezierCurveTo(a+w*.2,b-h,a+w*.48,b-h*.98,a+w*.5,b-h*.55);x.lineTo(a+w*.5,b);x.closePath();x.fill();x.fillStyle='#10161c';x.beginPath();x.moveTo(a-w*.34,b-h*.52);x.bezierCurveTo(a-w*.32,b-h*.86,a-w*.14,b-h*.9,a,b-h*.9);x.bezierCurveTo(a+w*.14,b-h*.9,a+w*.32,b-h*.86,a+w*.34,b-h*.52);x.quadraticCurveTo(a,b-h*.44,a-w*.34,b-h*.52);x.fill();x.fillStyle='#d8322a';x.fillRect(a-w*.5,b-h*.32,w,h*.06);x.fillStyle='#3a444c';x.fillRect(a-w*.5,b-h*.1,w,h*.1)};
const gl=(x,a,b,r,c)=>{const g=x.createRadialGradient(a,b,0,a,b,r);g.addColorStop(0,c);g.addColorStop(1,'#000');x.globalCompositeOperation='lighter';x.fillStyle=g;x.fillRect(a-r,b-r,2*r,2*r)};
const c1=X(4.7),c2=X(9.2),c3=X(18.9),c4=X(23.4),t1=X(31.6),t2=X(38);
const veh=sheet(-1.05,x=>{const lamp=(a,b,w,d)=>{x.fillStyle='#2a0604';for(const e of[-1,1]){x.beginPath();x.arc(a+e*w*d,b,w>60?8:6,0,7);x.fill()}};lorry(x,c1,tb,60,'#c9782c');car(x,c2,tb,44,'#c8302a');car(x,c3,tb,44,'#d9dde0');car(x,c4,tb,44,'#2f6fb8');train(x,t1,tb,70);train(x,t2,tb,70);lamp(t2,tb-24,70,.36);lamp(c4,tb-16,44,.4);lamp(c3,tb-16,44,.4);
 x.fillStyle='#ff8a2b';const p=X(14.4);x.fillRect(p-5.5,tb-30,11,16);x.fillStyle='#1b2733';x.fillRect(p-5,tb-15,4.2,15);x.fillRect(p+.8,tb-15,4.2,15);x.beginPath();x.arc(p,tb-34.5,4.4,0,7);x.fillStyle='#e9bd94';x.fill();x.beginPath();x.arc(p,tb-36,5,3.14,6.28);x.fillStyle='#ffd23f';x.fill()},{box:[20,1150,1060,1440],grp:1,tr:.14,th:2,gl:1.8,glow:x=>{for(const[a,b,w]of[[c1,tb-20,46],[c2,tb-15,40]])for(const d of[-.38,.38])gl(x,a+d*w*1.05,b,13,'#fff3d0');for(const d of[-.4,.4]){gl(x,c4+d*44,tb-16,10,'#ff2412');gl(x,c3+d*44,tb-16,10,'#ff2412')}for(const d of[-.36,.36]){gl(x,t1+d*70,tb-24,14,'#fff6dc');gl(x,t2+d*70,tb-24,15,'#ff1c0c')}}});
// front cut face
const fr=sheet(-.9,x=>{outer(x,cx,by,m);x.fillStyle='#d5d8d0';x.fill();x.globalCompositeOperation='destination-out';for(const t of tubes){inner(x,cx,by,m,t);x.fill()}x.globalCompositeOperation='source-atop';x.strokeStyle='#8f968f';x.lineWidth=1.4;for(let i=0;i<=74;i++){for(const y of[by-9.1*m+11,by-11]){x.beginPath();x.arc(cx-21*m+16+i*12.95,y,2.1,0,7);x.fillStyle='#6d756f';x.fill()}}},{box:[20,1150,1060,1440],grp:1,live:1,tr:.2,th:6,rimK:1.5,rim:'#fff3df'});
const tg=['CARS','EXIT','CARS','TRAIN','TRAIN'].map((s,i)=>lab(-.5,X(tubes[i][0]+tubes[i][1]/2),by+40,s,{fs:i==1?26:33,p:i==1?18:26,bg:i==1?'#2f9d5c':i>2?'#d8432f':'#f1e7d2',c:i==1||i>2?'#fff':'#17202b'}));
const bh=sheet(-.8,x=>{for(const t of tubes){inner(x,cx,by,m,t,-1);x.fillStyle='#b56a26';x.fill()}x.globalCompositeOperation='source-atop';x.fillStyle='#4e2810';for(const t of tubes){const a=X(t[0]),w=t[1]*m,n=Math.max(2,Math.round(w/29));for(let i=0;i<=n;i++)x.fillRect(a+i*w/n-3,tt-6,6,tb-tt+12);for(const v of[.3,.6,.85])x.fillRect(a-6,tt+(tb-tt)*v,w+12,5)}},{grp:1,box:[20,1150,1060,1440],tr:.3,rimK:1});
const sea=[0,1,2].map(i=>sheet(-.6+i*.18,x=>{poly(x,wave(1300+i*26,13,50+i*9,i*2.1),['#1d6f9a','#155a86','#0f4670'][i])},{box:[-M,1270,W+M,H+M],tr:.4,op:1,live:0,cast:0}));
const wt=lab(-.45,540,1000,'73,500 TONNES',{fs:52,bg:'#e8963a',c:'#1b1206',r:-.02});
// shadow box frames, dark
cave(-2.2,'#0f2f66',[8,66,1072,1888],.007,2,{tr:.1,rimK:.6,e:.09});cave(-.3,'#071633',[-14,40,1094,1906],.009,4.4,{tr:.05,rimK:.6,e:.09});

const w=(s,n)=>E.W('plan',s,n),t0=E.cut('plan'),cc=w('cars'),ti=w('trains'),na=w('narrow'),we=w('weighs'),se=w('seal'),fl=w('floats'),cr=w('two');
return t=>{const k=E.k,pp=E.pop,f=k(t,se+.9,1.1),bob=f*(-34+9*Math.sin((t-se)*2.2)),rl=f*.008*Math.sin((t-se)*1.7);
const z=E.mix(1,1.13,k(t,cc-.8,1.6))-.09*k(t,we-.3,1.2);cam(540,960+k(t,cc-.8,1.6)*120-40*k(t,we-.3,1.2),z,.16*Math.sin(t*.5),.1*Math.sin(t*.37));
clip(bF,0,k(t,t0+.2,.9));clip(bP,0,k(t,t0+.5,1));clip(bS,0,k(t,t0+1,.8));clip(bC,0,k(t,t0+1.3,.9));clip(bY,0,k(t,t0+1.2,1));
for(let i=8;i>=1;i--){const u=k(t,cr-1.0+(8-i)*.07,.5,E.out);mv(sg[i],0,(1-u)*700+bob,1,rl);op(sg[i],u>0?1:0)}
const u=k(t,cr-.4,.5,E.out);for(const q of[inn,veh,fr])mv(q,0,(1-u)*700+bob,1,rl);
tg.forEach((q,i)=>{const p=pp(t,[w('two'),na,w('two')+.2,w('two',1),w('two',1)+.15][i])*(1-k(t,se-.1,.3));mv(q,0,0,Math.max(.001,p))});
op(inn,1,.35+.65*k(t,cr-.1,.5)+.12*Math.exp(-Math.abs(t-cc)*3)+.12*Math.exp(-Math.abs(t-ti)*3));
mv(bh,0,bob+(1-k(t,se+.1,.45,E.out))*0,1,rl);op(bh,k(t,se+.1,.35));mv(wt,0,0,pp(t,we+.2)*(1-k(t,se-.1,.3)));
sea.forEach((q,i)=>{const r=k(t,se+.45,1.1,E.out);op(q,r>0?.93:0);mv(q,34*Math.sin(t*(.9+i*.2)+i*2),(1-r)*640+5*Math.sin(t*2+i))})}}
