import{T,G,P,seed,rn,rr,pick,sheet,led,poly,strip,cave,stone,wave,ridge,fish,grass,bird,mv,op,clip,cam,lab,W,H}from'./film-paper.js';const M=70;
export default(E,{sink:ph,float})=>{seed(5);G.uKey.value=.5;G.uAmb.value=.13;G.uAmbC.value.set('#8fd0e6');
led(0,560,640,430,1.0,'#7fe6e0',-5);led(1,540,1200,470,.75,'#ff9d42',-3);led(2,60,1000,300,.12,'#3fb6d8',-4);led(3,1020,960,300,.12,'#3fb6d8',-4);
const fillP=poly;
// ---- true scale: 18 px = 1 m on the plane of the tunnel's end. The sea surface is y=624. Camera looks north, 15 m down, 300 m away.
const mw=18,SY=624,VY=894,q=L=>1/(1+L/300),yy=(d,L=0)=>VY+((SY+d*mw)-VY)*q(L),xx=(m,L=0)=>540+m*mw*q(L);
sheet(-7,x=>{const g=x.createLinearGradient(0,560,0,1250);g.addColorStop(0,'#4fb4b4');g.addColorStop(.34,'#1f6d80');g.addColorStop(1,'#0a2c44');x.fillStyle=g;x.fillRect(-M,-M,W+2*M,H+2*M)},{tr:.85,cast:0,glow:x=>{x.globalCompositeOperation='lighter';for(let i=0;i<13;i++){const a=560+(i-6)*70+rr(-20,20),s=(i-6)*70,g=x.createLinearGradient(0,600,0,1200);g.addColorStop(0,'rgba(120,215,210,.34)');g.addColorStop(1,'rgba(120,215,210,0)');x.fillStyle=g;x.beginPath();x.moveTo(a-12,600);x.lineTo(a+16,600);x.lineTo(a+s+60,1200);x.lineTo(a+s-30,1200);x.fill()}},gl:.55});
// the trench, dug 12 m into a seabed 28 m down, 100 m wide at the top: four true cross-sections, near to far
const trench=(L,z,c,o={})=>sheet(z,x=>{const p=[[-M,H+M]],w=x=>rr(-2.2,2.2)*q(L)*2;for(let i=-M;i<xx(-50,L);i+=9)p.push([i,yy(28,L)+w()+Math.sin(i*.02+L)*4*q(L)]);for(let k=0;k<=14;k++)p.push([xx(-50+25*k/14,L),yy(28+12*k/14,L)+w()]);for(let k=14;k>=0;k--)p.push([xx(50-25*k/14,L),yy(28+12*k/14,L)+w()]);for(let i=xx(50,L);i<W+M;i+=9)p.push([i,yy(28,L)+w()+Math.sin(i*.02+L)*4*q(L)]);p.push([W+M,H+M]);poly(x,p,c);x.globalCompositeOperation='source-atop';for(let i=0;i<260;i++)stone(x,rr(-M,W+M),rr(yy(28,L)+4,yy(40,L)+60),rr(2,7)*q(L),pick(['#0000002a','#ffffff14','#00000030','#ffe9c012']))},o);
trench(1100,-6.4,'#1c5a68',{tr:.55});trench(620,-6,'#1f5258',{tr:.45});trench(330,-5.6,'#2e4f4c',{tr:.4});trench(140,-5.2,'#4b5344',{tr:.34});
// herring, a few hundred, each about a foot long
sheet(-4.9,x=>{for(const[a,b,n,w,h]of[[884,800,90,100,46],[196,880,70,70,34]])for(let i=0;i<n;i++){const t=rn()*6.28,r=Math.sqrt(rn());fish(x,a+Math.cos(t)*r*w,b+Math.sin(t)*r*h,rr(.1,.15),pick(['#9fd2cf','#74b4b8','#c3e6e0']),1)}},{box:[60,700,1060,960],tr:.6,th:1});
// gravel bed: level, 50 m wide, running from under the piece towards us
sheet(-4.7,x=>{poly(x,[[xx(-25.5,60),yy(40,60)],[xx(25.5,60),yy(40,60)],[540+25.5*18*2.436,H+M],[540-25.5*18*2.436,H+M]],'#5f5442');x.globalCompositeOperation='source-atop';for(let y=yy(40,60);y<H+M;y+=0){const s=(y-VY)/450,r=2.6*s*s+1.4;for(let i=-M;i<W+M;i+=r*2.1)stone(x,i+rr(-r,r),y+rr(-r,r)*.6,r*rr(.8,1.35),pick(['#7d6f55','#6a5d46','#8b7c60','#564b39','#746750','#4a4132']));y+=r*1.05}},{tr:.3});
const PC=[];// ---- the tunnel piece: 42 m wide, 9 m high, sealed with bulkheads
const ex=540,ey=SY+26.6*mw,TW=42*mw,TH=9.1*mw,x0=ex-TW/2,y0=ey-TH/2;
// tubes: [left, width, bottom offset] in metres, from the owner's drawing: road, corridor, road, rail, rail
const tubes=[[1.1,11.4,1.5],[13.2,2.4,1.5],[16.3,11.4,1.5],[28.8,5.6,1.5],[35.2,5.6,1.5]];
const outl=(x,s=1,dx=0,dy=0)=>{const c=1.0*mw*s,w=TW*s,h=TH*s,a=ex-w/2+dx,b=ey+TH/2-h+dy;x.beginPath();x.moveTo(a+c,b);x.lineTo(a+w-c,b);x.lineTo(a+w,b+c*.8);x.lineTo(a+w,b+h);x.lineTo(a,b+h);x.lineTo(a,b+c*.8);x.closePath()};
const hole=(x,[l,w,b],g=0)=>{const a=x0+l*mw-g,t=y0+1.15*mw-g,B=y0+TH-b*mw+g,r=a+w*mw+2*g,c=(w>4?1.5:.4)*mw;x.beginPath();x.moveTo(a+c,t);x.lineTo(r-c,t);x.lineTo(r,t+c*.62);x.lineTo(r,B);x.lineTo(a,B);x.lineTo(a,t+c*.62);x.closePath()};
const roof=yy(22.05);for(let i=8;i>=1;i--){const k=q(24.1*i),t=VY+(roof-VY)*k,b=VY+(ey+TH/2-VY)*k,w=TW*k,c=mw*k;PC[8-i]=sheet(-4.5+(8-i)*.14,x=>{x.beginPath();x.moveTo(ex-w/2+c,t);x.lineTo(ex+w/2-c,t);x.lineTo(ex+w/2,t+c*.8);x.lineTo(ex+w/2,b);x.lineTo(ex-w/2,b);x.lineTo(ex-w/2,t+c*.8);x.closePath();x.fillStyle=['','#8fa6a4','#829b9b','#759092','#688488','#5b797e','#4f6d74','#436169','#38555f'][i];x.fill()},{grp:1,tr:.16,box:[60,900,1020,1260],rimK:1.2})}
// roof fittings
PC[8]=sheet(-3.45,x=>{x.fillStyle='#e0b04a';for(const k of[-270,270]){x.fillRect(ex+k-18,y0-16,36,17);poly(x,[[ex+k-9,y0-15],[ex+k,y0-30],[ex+k+9,y0-15]],'#e0b04a')}},{grp:1,box:[60,900,1020,1060]});
PC[9]=sheet(-3.3,x=>{for(const t of tubes){hole(x,t,4);x.fillStyle='#e8963a';x.fill()}},{grp:1,box:[60,980,1020,1260],tr:.5,cast:0,gl:1.15,glow:x=>{for(const t of tubes){x.save();hole(x,t,4);x.clip();const a=x0+t[0]*mw,w=t[1]*mw,g=x.createRadialGradient(a+w/2,ey-10,4,a+w/2,ey,w*.75+40);g.addColorStop(0,'#ffb04e');g.addColorStop(.5,'#cf5f14');g.addColorStop(1,'#5e2206');x.fillStyle=g;x.fillRect(a-9,y0,w+18,TH);x.restore()}}});
// steel bulkhead ribs
PC[10]=sheet(-3.16,x=>{x.fillStyle='#5a2c10';for(const t of tubes){x.save();hole(x,t,4);x.clip();const a=x0+t[0]*mw,w=t[1]*mw,n=Math.max(2,Math.round(w/25));for(let i=0;i<=n;i++)x.fillRect(a+i*w/n-2.6,y0,5.2,TH);for(const v of[.3,.55,.78])x.fillRect(a-9,y0+TH*v,w+18,5);if(w>100){x.fillRect(a+w*.42,y0+TH*.52,w*.16,TH*.3);x.fillStyle='#ffcf7a';x.beginPath();x.arc(a+w*.5,y0+TH*.6,4,0,7);x.fill();x.fillStyle='#5a2c10'}x.restore()}},{grp:1,box:[60,980,1020,1260],tr:.1});
PC[11]=sheet(-3,x=>{outl(x);x.fillStyle='#aebbb6';x.fill();x.globalCompositeOperation='destination-out';for(const t of tubes){hole(x,t);x.fill()}x.globalCompositeOperation='source-atop';
 // Gina rubber ring
 x.strokeStyle='#0b0d0f';x.lineWidth=12;x.beginPath();x.rect(x0+10,y0+11,TW-20,TH-21);x.stroke();x.strokeStyle='#4a5257';x.lineWidth=2;x.stroke();x.fillStyle='#8b968f';for(let i=0;i<40;i++){x.beginPath();x.arc(x0+22+i*18.25,y0+TH-10,1.7,0,7);x.fill()}},{grp:1,live:1,box:[60,980,1020,1260],tr:.22,rim:'#fff0d6',rimK:1.3,th:4});
// ---- steel cables
PC[12]=sheet(-2.6,x=>{x.strokeStyle='#dfe7e2';for(const k of[-279,-261,261,279]){x.lineWidth=3;x.beginPath();x.moveTo(ex+k*.93,60);x.lineTo(ex+k,y0-26);x.stroke()}x.lineWidth=2;},{grp:1,cast:0,box:[60,40,1020,1080],th:1.5,rimK:1.6,tr:.3});
// ---- depth ruler: true to the picture's scale (5.49 px = 1 ft)
sheet(-1,x=>{x.fillStyle='#d8cbb0';x.fillRect(26,560,64,797);x.fillStyle='#17303a';x.font='600 26px B';x.textAlign='right';for(let f=0;f<=130;f+=5){const y=SY+f*5.486;x.fillRect(26,y-1.2,f%10?14:24,f%10?2:3);if(f%20==0||f==130)x.fillText(f,86,y+9)}x.save();x.translate(76,1010);x.rotate(-1.5708);x.restore()},{box:[10,540,120,1380],tr:.22});
// ---- dark foreground for the words
sheet(-.6,x=>{const g=x.createLinearGradient(0,1330,0,1600);g.addColorStop(0,'rgba(5,11,16,0)');g.addColorStop(.5,'rgba(5,11,16,.62)');g.addColorStop(1,'rgba(5,11,16,.86)');x.fillStyle=g;x.fillRect(-M,1330,W+2*M,H)},{cast:0,recv:0,flat:0,rimK:0,th:0,tr:0});
// ---- the real photo, its water cut away with scissors
const cut=[[-M,-M]];for(let i=-M;i<=W+M;i+=6)cut.unshift([i,612+18*Math.sin(i/61+.6)+9*Math.sin(i/23)+34*Math.sin(i/250+2.2)]);cut.unshift([W+M,-M]);
sheet(0,x=>{fillP(x,cut,'#fff');x.globalCompositeOperation='source-atop';const w=1300,h=w*2133/3200;const cw=.7*3200,ch=cw*(750/1180);x.drawImage(ph,.115*3200,.12*2133,cw,ch,-50,-50,1180,750);const p=new Path2D;cut.slice(1,-1).forEach((q,i)=>i?p.lineTo(q[0],q[1]):p.moveTo(q[0],q[1]));x.strokeStyle='#fbf6ea';x.lineWidth=13;x.stroke(p)},{box:[-M,-M,W+M,730],tr:.42,flat:.6,th:6,rimK:.4});
led(4,560,330,620,.62,'#ffffff',0);led(5,540,1480,520,.5,'#ff9d42',0);
sheet(.35,x=>{strip(x,40,440,'REAL PHOTO · MAY 2026',{l:1,fs:36,r:-.02});strip(x,46,490,'Photo: Sund & Bælt',{l:1,fs:22,bg:'#17303a',c:'#eaf4f2',p:24,r:-.02});},{tr:.25,rimK:.5});

const ff=sheet(1.2,x=>{const iw=2133*(W+2*M)/(H+2*M);x.filter='contrast(1.12) brightness(.86) saturate(1.15)';x.drawImage(float,900,0,iw,2133,-M,-M,W+2*M,H+2*M);x.filter='none';x.fillStyle='#fbf6ea';x.fillRect(-M,H+M-26,W+2*M,26)},{tr:.42,flat:.5,cast:0});
const fc=lab(1.3,250,250,'REAL PHOTO',{fs:36,r:-.02}),fd=lab(1.29,235,302,'Photo: Sund & Bælt',{fs:22,bg:'#17303a',c:'#eaf4f2',p:24,r:-.02}),hr=lab(.36,800,560,'ABOUT 14 HOURS',{fs:38,bg:'#e8963a',c:'#1b1206',r:.02}),mm=lab(.36,540,1010,'WITHIN MILLIMETERS',{fs:46,r:-.015});
const dust=[-1,1].map(s=>sheet(-2.4,x=>{const g=x.createRadialGradient(540+s*400,1330,5,540+s*400,1330,170);g.addColorStop(0,'rgba(190,165,120,.75)');g.addColorStop(1,'rgba(190,165,120,0)');x.fillStyle=g;x.fillRect(340+s*400,1130,400,400)},{box:[340+s*400,1130,740+s*400,1530],cast:0,recv:0,flat:0,rimK:0,th:0}));
const w=(s,n)=>E.W('sink',s,n),t0=E.cut('sink'),tw=w('two'),ld=w('landed'),h=w('fourteen');
return t=>{const k=E.k,pp=E.pop,o=k(t,tw-.35,.8),u=k(t,tw+.1,ld-tw+.1,x=>{x=E.cl(x);return x<.85?x*1.08:.918+.082*(1-(1-(x-.85)/.15)**2)}),dy=E.mix(-250,159,u);
mv(ff,0,-o*2150);op(ff,o<1?1:0);mv(fc,0,-o*2150,pp(t,t0+.5));mv(fd,0,-o*2150,pp(t,t0+.65));if(o>=1){op(fc,0);op(fd,0)}else{op(fc,1);op(fd,1)}
PC.forEach((m,i)=>mv(m,0,dy*(i<8?q(24.1*(8-i)):1)));dust.forEach((m,i)=>{const v=k(t,ld+.05,1.6,E.out);op(m,v>0?(1-v)*1:0);mv(m,(i?1:-1)*v*110,-v*30,.6+v*.9)});
mv(hr,0,0,pp(t,h-.1));mv(mm,0,0,pp(t,w('millimeters')-.2));const a=k(t,t0,tw-t0,x=>x);if(o<.5)cam(540,960,1.12-.1*a,0,0);else cam(540,960+50*k(t,tw,4),1+.05*k(t,tw,5),.14*Math.sin(t*.5),.08*Math.sin(t*.4))}}
