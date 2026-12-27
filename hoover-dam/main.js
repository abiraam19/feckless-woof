const W=1080,H=1920,g=document.getElementById('c').getContext('2d'),C=.8660254,Y1=6.2,HD=7.26,PI=Math.PI,TAU=PI*2;
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lp=(a,b,t)=>a+(b-a)*t,sg=(t,a,b)=>cl((t-a)/(b-a)),ss=t=>{t=cl(t);return t*t*(3-2*t)},eo=t=>1-(1-cl(t))**3,bk=t=>{t=cl(t)-1;return 1+t*t*(2.8*t+1.8)},env=(t,a,b,f=.35)=>Math.min(sg(t,a,a+f),1-sg(t,b-f,b)),hs=n=>{n=Math.sin(n*127.1+311.7)*43758.5453;return n-Math.floor(n)};
const S=[.5,6.75,12.8,20.75,27,33.2,37.9,44.55,51.85,55.4],D=[5.913,5.703,7.601,5.967,5.939,4.368,6.367,7.015,3.298,3.858];
const INK='#22303c',WAT='#2f93cc',CON='#d3c9b6',STE='#6f8291',COP='#e2843a',ELE='#ffc02e',RED='#d9483b',BG='#dfeaee';
const hex=h=>[1,3,5].map(i=>parseInt(h.substr(i,2),16)),mix=(a,b,t)=>{a=hex(a);b=hex(b);return'#'+a.map((v,i)=>Math.round(lp(v,b[i],t)).toString(16).padStart(2,'0')).join('')};
const T3=c=>[mix(c,'#fff8ec',.28),c,mix(c,'#231a2c',.24)];
// camera
const K=[[0,3,3,3.4,66],[3.2,3,3,3.4,60],[6.4,2.4,4,3.2,64],[7.4,.2,6.2,3,104],[12.4,.4,6.2,2.6,112],[13.4,2.6,2.4,5.2,78],[16.7,2.8,2.6,5,82],[17.9,3.2,6.2,3.8,83],[20.3,3.2,6.2,3.8,86],[21.4,-3.2,5,5.4,92],[26.6,-3.2,5.6,4.2,104],[27.8,-2,6.2,1.4,120],[30.5,3.4,6.2,-.8,122],[32.9,8.8,6.2,-.4,136],[34,9.4,6.2,.4,165],[37.6,9.4,6.2,.5,172],[44,9.4,6.2,1,176],[45.5,8.4,1.6,5.4,60],[51.5,8.8,.8,6,56],[52.6,12.6,5,1.2,92],[55,13.4,5,1.2,86],[57,4.2,2,1.9,37.5],[60,4.2,2,1.9,36.5]];
let cx,cy,cz,k;const SY=950;
function cam(t){let i=0;while(i<K.length-2&&t>K[i+1][0])i++;const a=K[i],b=K[i+1],u=ss(sg(t,a[0],b[0]));cx=lp(a[1],b[1],u);cy=lp(a[2],b[2],u);cz=lp(a[3],b[3],u);k=Math.exp(lp(Math.log(a[4]),Math.log(b[4]),u))}
const P=(x,y,z)=>[W/2+((x-y)-(cx-cy))*C*k,SY+(((x+y)/2-z)-((cx+cy)/2-cz))*k];
const path=p=>{g.beginPath();p.forEach((q,i)=>i?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]));g.closePath()};
const poly=(ps,c)=>{path(ps.map(p=>P(...p)));g.fillStyle=c;g.fill();if(typeof c=='string'&&c[0]=='#'){g.strokeStyle=c;g.lineWidth=.8;g.stroke()}};
const line=(ps,c,w,dash)=>{g.beginPath();ps.map(p=>P(...p)).forEach((q,i)=>i?g.lineTo(...q):g.moveTo(...q));g.strokeStyle=c;g.lineWidth=w;g.lineCap=g.lineJoin='round';g.setLineDash(dash||[]);g.stroke();g.setLineDash([])};
function box(x0,y0,z0,x1,y1,z1,c){const[a,b,d]=T3(c);poly([[x0,y0,z1],[x1,y0,z1],[x1,y1,z1],[x0,y1,z1]],a);poly([[x0,y1,z0],[x1,y1,z0],[x1,y1,z1],[x0,y1,z1]],b);poly([[x1,y0,z0],[x1,y1,z0],[x1,y1,z1],[x1,y0,z1]],d)}
function cyl(x,y,z0,z1,r,c){const[a,b,d]=T3(c),p=P(x,y,z0),q=P(x,y,z1),rx=r*1.2247*k,ry=r*.707*k;const gr=g.createLinearGradient(p[0]-rx,0,p[0]+rx,0);gr.addColorStop(0,b);gr.addColorStop(.55,b);gr.addColorStop(.56,mix(b,d,.55));gr.addColorStop(.78,mix(b,d,.55));gr.addColorStop(.79,d);g.fillStyle=gr;g.beginPath();g.ellipse(p[0],p[1],rx,ry,0,0,PI);g.lineTo(q[0]-rx,q[1]);g.ellipse(q[0],q[1],rx,ry,0,PI,0,true);g.fill();g.fillStyle=a;g.beginPath();g.ellipse(q[0],q[1],rx,ry,0,0,TAU);g.fill()}
// 2D section plane at y=Y
function sec(f,Y=Y1){const o=P(0,Y,0);g.save();g.transform(C*k,.5*k,0,-k,o[0],o[1]);f();g.restore()}
const sp=(p,c)=>{path(p);g.fillStyle=c;g.fill()};
const off=(y,z)=>(Y1-y)**2*(.02+.04*z/HD),th=z=>.45+6.15*Math.max(0,1-z/HD)**1.7;
const WL=6.55,RL=.75,X0=-7,X1=15;
// penstock path
const PP=[];{const bz=(a,b,c,d,n)=>{for(let i=0;i<n;i++){const u=i/n,v=1-u;PP.push([0,1].map(j=>v*v*v*a[j]+3*v*v*u*b[j]+3*v*u*u*c[j]+u*u*u*d[j]))}};bz([-3.2,3.4],[-3.2,2],[-2.9,1],[-2,.1],24);bz([-2,.1],[-1.2,-.7],[-.6,-1.25],[.6,-1.25],24);bz([.6,-1.25],[3,-1.25],[5,-1.25],[6.6,-1.25],24);bz([6.6,-1.25],[7.8,-1.25],[7.7,-.42],[8.8,-.42],24);PP.push([8.8,-.42])}
const PL=[0];for(let i=1;i<PP.length;i++)PL.push(PL[i-1]+Math.hypot(PP[i][0]-PP[i-1][0],PP[i][1]-PP[i-1][1]));const PT=PL.at(-1);
const pp=s=>{s=cl(s,0,PT-1e-4);let i=0;while(PL[i+1]<s)i++;const u=(s-PL[i])/(PL[i+1]-PL[i]);return[lp(PP[i][0],PP[i+1][0],u),lp(PP[i][1],PP[i+1][1],u)]};
const stro=(p,c,w)=>{g.beginPath();p.forEach((q,i)=>i?g.lineTo(...q):g.moveTo(...q));g.strokeStyle=c;g.lineWidth=w;g.lineCap='butt';g.lineJoin='round';g.stroke()};
const BA=[['#9c4f3a',-3,1],['#b9603f',1,2.7],['#cf7a4c',2.7,4.4],['#c06a48',4.4,6],['#dd9560',6,7.4],['#e8ae78',7.4,8.7]];
function canyon(){for(let j=0;j<6;j++){const[c,a,b]=BA[j];for(let i=0;i<11;i++){const x=X0+i*2;box(x,-3.2,a,x+2,-j*.24-hs(i*7+j*3)*.28*(j?1:0),b+(j==5?hs(i+5)*.5:0),c)}}
 for(let i=0;i<16;i++){const x=X0+.6+i*1.38,y=-2.1-hs(i)*.8;cyl(x,y,8.7,9.25+hs(i+9)*.2,.13,'#7f9a5b')}}
function pylon(x,y,z){const c=INK,w=Math.max(1.6,k*.035);line([[x-.28,y,z],[x,y,z+2.5]],c,w);line([[x+.28,y,z],[x,y,z+2.5]],c,w);line([[x,y-.5,z+1.7],[x,y+.5,z+1.7]],c,w);line([[x,y-.38,z+2.15],[x,y+.38,z+2.15]],c,w);line([[x-.18,y,z+.9],[x+.13,y,z+1.4]],c,w*.6);line([[x+.18,y,z+.9],[x-.13,y,z+1.4]],c,w*.6)}
const PY=[[7.4,-1.9],[10.6,-1.9],[14,-1.9]];
function wires(t){const on=ss(sg(t,48.2,49.6)),A=[10.7,3.2,3.5];for(const o of[-.45,0,.45]){const pts=[];const seg=(a,b,s)=>{for(let i=0;i<=14;i++){const u=i/14;pts.push([lp(a[0],b[0],u),lp(a[1],b[1],u),lp(a[2],b[2],u)-s*4*u*(1-u)])}};const q=PY.map(([x,y])=>[x,y+o,10.75]);seg([A[0],A[1]+o*2.4,A[2]],q[1],.4);seg(q[1],q[2],.3);seg(q[2],[18,-1.9+o,10.75],.2);line(pts,'#46525c',Math.max(1.2,k*.02));const p2=[];[q[1],q[0]].forEach((a,i,r)=>{if(i){for(let j=0;j<=10;j++){const u=j/10;p2.push([lp(r[0][0],a[0],u),a[1],a[2]-.3*4*u*(1-u)])}}});line(p2,'#46525c',Math.max(1.2,k*.02));
 if(on>0){const n=pts.length;line(pts.slice(0,Math.max(2,Math.ceil(n*on))),ELE,Math.max(3,k*.05));if(on>=1)for(let i=0;i<5;i++){const u=((t*.7+i/5+o)%1+1)%1,p=P(...pts[Math.floor(u*(n-1))]);g.fillStyle='#fff';g.beginPath();g.arc(p[0],p[1],5,0,TAU);g.fill()}}}}
function tower(x,y,z0,z1){cyl(x,y,z0,z1,.4,'#dcd3c2')}
function dam(h,t){const n=20,m=18,[a,b,d]=T3(CON);for(let i=0;i<n;i++){const y0=lp(-.1,Y1,i/n),y1=lp(-.1,Y1,(i+1)/n);for(let j=0;j<m;j++){const z0=HD*j/m;if(z0>=h)break;const z1=Math.min(h,HD*(j+1)/m),st=ss(z0/HD);const c=mix(mix(b,a,.25),d,.25+.6*st);poly([[off(y0,z0)+th(z0),y0,z0],[off(y1,z0)+th(z0),y1,z0],[off(y1,z1)+th(z1),y1,z1],[off(y0,z1)+th(z1),y0,z1]],(i+j)%2?c:mix(c,'#ffffff',.05))}}
 const up=[],dn=[];for(let i=0;i<=n;i++){const y=lp(-.1,Y1,i/n);up.push([off(y,h),y,h]);dn.unshift([off(y,h)+th(h),y,h])}poly([...up,...dn],a);
 if(h>=HD-.01){line(up.map(p=>[p[0]+.22,p[1],HD]),'#8d8577',k*.17);line(up.map(p=>[p[0]+.22,p[1],HD]),'#fff',k*.02,[k*.12,k*.12]);for(let i=0;i<3;i++){const y=((i*2.3+t*.35)%6),x=off(y,HD)+.16;box(x,y,HD,x+.13,y+.26,HD+.13,[RED,ELE,'#fff6e6'][i])}}}
function section(t,h,wl){sec(()=>{
 const R=[[X0,-3],[X1,-3],[X1,-.25],[11.2,-.25],[11.2,-1.9],[7.6,-1.9],[7.6,0],[-1.3,0],[-2.2,2.6],[X0,2.6]];sp(R,'#a9573d');g.save();path(R);g.clip();[[-3,-2.2,'#83402f'],[-1.5,-.9,'#b9654a'],[1,1.6,'#c4744f']].forEach(([a,b,c],i)=>{g.beginPath();g.moveTo(X0,a);for(let x=X0;x<=X1;x+=.5)g.lineTo(x,a+Math.sin(x*.9+i*2)*.14);for(let x=X1;x>=X0;x-=.5)g.lineTo(x,b+Math.sin(x*.9+i*2+.4)*.14);g.fillStyle=c;g.fill()});for(let i=0;i<70;i++){g.fillStyle='#ffffff18';const x=X0+hs(i)*22,z=-3+hs(i+99)*5.6;g.fillRect(x,z,.22,.07)}g.restore();
 // water
 const wt=[[X0,2.6],[-2.2,2.6],[-1.3,0],[0,0],[0,wl],[X0,wl]];if(wl>2.7){const gr=g.createLinearGradient(0,wl,0,0);gr.addColorStop(0,'#56b4df');gr.addColorStop(.5,'#2783bd');gr.addColorStop(1,'#134f86');sp(wt,gr)}else sp([[-1.3-.9*wl/2.6,wl],[-1.3,0],[0,0],[0,wl]],WAT);
 g.save();path(wt);g.clip();for(let i=0;i<34;i++){const x=X0+((hs(i)*7+t*.22)%7),z=hs(i+40)*wl;g.fillStyle='#ffffff30';g.fillRect(x,z,.4,.035)}g.restore();
 // penstock
 stro(PP,'#33414d',.78);stro(PP,'#8fa3b0',.68);const fl=t>21?1:0;stro(PP,'#1d5f92',.5);
 const fill=PT*ss(sg(t,26.6,32.6));if(t>26.6){const q=[];for(let s=0;s<=fill;s+=.1)q.push(pp(s));if(q.length>1)stro(q,'#3fb0ea',.5);const sp0=t<33?2+7*sg(t,27,32.6):5;const ph=t<33?2*(t-27)+7*(t-27)**2/11.2:t*5;for(let i=0;i<70;i++){const s=((i/70*PT+ph)%PT+PT)%PT;if(s>fill)continue;const L=.12+.06*sp0,a=pp(s),b=pp(s-L);const o=(hs(i)-.5)*.36;stro([[b[0],b[1]+o],[a[0],a[1]+o]],i%3?'#d8f3ff':'#fff',.035)}}
 // dam section
 const Q=[[0,0]];for(let j=0;j<=24;j++){const z=h*j/24;Q.push([th(z),z])}Q.push([0,h]);sp(Q,'#c6bba6');g.save();path(Q);g.clip();g.strokeStyle='#a99d88';g.lineWidth=.018;for(let z=.42;z<h;z+=.42){g.beginPath();g.moveTo(0,z);g.lineTo(7,z);g.stroke()}for(let r=0;r<18;r++)for(let c=0;c<9;c++){g.beginPath();g.moveTo(c*.85+(r%2)*.42,r*.42);g.lineTo(c*.85+(r%2)*.42,r*.42+.42);g.stroke()}for(let i=0;i<90;i++){g.fillStyle='#9e927c';g.fillRect(hs(i)*6.6,hs(i+200)*HD,.06,.045)}g.fillStyle='#4b5661';g.fillRect(.55,1.1,.22,.32);g.fillRect(.5,3.2,.2,.3);g.restore();g.strokeStyle=INK;g.lineWidth=.035;path(Q);g.stroke();
 // intake tower in section
 if(t>5.5||1){const top=lp(2.6,8.1,ss(sg(t,1.6,3.6)));g.fillStyle='#e6decd';g.fillRect(-3.62,2.6,.84,top-2.6);if(top>8){g.fillStyle='#fff6e6';g.fillRect(-3.74,8.02,1.08,.18);g.fillStyle='#2783bd';g.fillRect(-3.42,2.6,.44,3.95);for(let i=0;i<7;i++){g.fillStyle=INK;g.fillRect(-3.68,3+i*.5,.26,.2);g.fillRect(-2.98,3+i*.5,.26,.2)}}
 if(t>20.7&&t<33)for(let i=0;i<60;i++){const u=(hs(i)+t*(.35+.2*hs(i+7)))%1,sd=i%2?1:-1,z=3.1+(i%7)*.5,r=(1-u)**1.4*2.2;const x=-3.2+sd*(.25+r);if(x>-.1)continue;g.fillStyle='#fff';g.globalAlpha=Math.min(1,u*3)*env(t,20.7,33);g.beginPath();g.arc(x,z+(hs(i+3)-.5)*r*.9,.055,0,TAU);g.fill();g.globalAlpha=1}}
 })}
function power(t){box(7.6,.2,-.25,11.2,Y1,2.75,'#e0d6c4');for(let i=0;i<8;i++){const y=.7+i*.68;poly([[11.21,y,1.1],[11.21,y+.36,1.1],[11.21,y+.36,2.2],[11.21,y,2.2]],'#4f7f9c')}
 const lit=ss(sg(t,45.2,46.6));for(let i=0;i<9;i++){const y=.5+i*.6;if(i<8)cyl(8.5,y+.2,2.75,3,.2,t>44.5&&lit*9>i?ELE:STE)}for(let i=0;i<4;i++){const y=.9+i*1.3;box(10.1,y,2.75,10.7,y+.7,3.2,'#8296a3');for(const o of[.12,.35,.58])cyl(10.45,y+o,3.2,3.5,.045,'#a3543c')}
 const w=t>33?t*TAU*3*.33:t<32.7?0:0;sec(()=>{g.fillStyle='#fbf3e2';g.fillRect(7.75,-1.75,3.3,4.35);g.fillStyle='#cabfa9';g.fillRect(7.75,-1.75,3.3,.95);g.fillRect(7.75,.35,3.3,.14);g.fillStyle='#bfb39c';g.fillRect(8.9,-.1,1,.45);
 stro([[8.0,-.42],[8.9,-.42]],'#33414d',.62);stro([[8.0,-.42],[8.95,-.42]],t>32.4?'#3fb0ea':'#1d5f92',.42);
 // draft tube
 stro([[9.4,-.6],[9.4,-1.15],[9.8,-1.42],[11.25,-1.42]],'#33414d',.6);stro([[9.4,-.6],[9.4,-1.15],[9.8,-1.42],[11.25,-1.42]],t>33.4?'#5cc0ec':'#1d5f92',.44);
 for(const[x,r]of[[8.85,.34],[9.95,.26]]){g.fillStyle='#33414d';g.beginPath();g.arc(x,-.42,r,0,TAU);g.fill();g.fillStyle=t>32.6?'#3fb0ea':'#1d5f92';g.beginPath();g.arc(x,-.42,r-.09,0,TAU);g.fill()}
 sp([[9.05,-.2],[9.75,-.2],[9.68,-.68],[9.12,-.68]],'#b8c6cf');for(let i=0;i<9;i++){const a=w+i*TAU/9;if(Math.sin(a)<0)continue;const x=9.4+Math.cos(a)*.33;stro([[x,-.2],[9.4+Math.cos(a+.35)*.27,-.68]],'#3e4d59',.035)}
 g.fillStyle='#53636f';g.fillRect(9.32,-.2,.16,1.9);
 g.fillStyle=COP;g.fillRect(8.5,.7,.24,.72);g.fillRect(10.06,.7,.24,.72);g.fillStyle='#33414d';g.fillRect(8.42,.64,.1,.84);g.fillRect(10.28,.64,.1,.84);g.fillStyle='#8b9aa5';g.fillRect(8.8,.74,1.2,.64);for(let i=0;i<14;i++){const a=w+i*TAU/14;if(Math.sin(a)<0)continue;const x=9.4+Math.cos(a)*.55;g.fillStyle=i%2?RED:'#3a78c9';g.fillRect(x-.06*Math.sin(a),.78,.12*Math.sin(a),.56)}g.fillStyle='#4a5a66';g.fillRect(9.1,1.5,.6,.2);g.fillStyle=ELE;g.fillRect(7.75,2.2,3.3,.09);g.fillRect(8.1,2.02,.5,.2);
 if(t>40.8){g.fillStyle=ELE;const u=(t*1.6)%1;g.fillRect(10.4,1,.35,.05);g.fillRect(10.72,1,.05,1.6);g.beginPath();g.arc(10.745,1+u*1.6,.07,0,TAU);g.fill()}})}
function river(t){poly([[11.2,0,RL],[X1,0,RL],[X1,Y1,RL],[11.2,Y1,RL]],'#5fbbe3');poly([[X1,0,-.25],[X1,Y1,-.25],[X1,Y1,RL],[X1,0,RL]],'#1f6fa6');for(let i=0;i<34;i++){const u=(hs(i)+t*.16*(t>33?1:.3))%1,x=11.3+u*3.4,y=.3+hs(i+31)*5.6;line([[x,y,RL],[x+.3,y,RL]],'#ffffffaa',k*.03)}sec(()=>{g.fillStyle='#2f93cc';g.fillRect(11.2,-.25,X1-11.2,RL+.25);if(t>33.4)for(let i=0;i<26;i++){const u=(hs(i)+t*.4)%1;g.fillStyle='#ffffffaa';g.fillRect(11.3+u*3.4,-.15+hs(i+3)*.75,.25,.03)}});poly([[X1,-3.2,-3],[X1,Y1,-3],[X1,Y1,-.25],[X1,-3.2,-.25]],'#7c3f31')}
const txt=(s,x,y,sz,o={})=>{g.font=`${o.w||700} ${sz}px Inter`;g.textAlign=o.al||'center';g.textBaseline='alphabetic';g.letterSpacing=(o.ls||0)+'px';g.lineJoin='round';if(o.halo!==0){g.strokeStyle=o.hc||BG;g.lineWidth=o.halo||12;g.setLineDash([]);g.strokeText(s,x,y)}g.fillStyle=o.c||INK;g.fillText(s,x,y);g.letterSpacing='0px'};
function pin(p,dx,dy,a,b,u){if(u<=0)return;const q=P(...p),e=[q[0]+dx*eo(u),q[1]+dy*eo(u)],s=dx<0?-1:1;g.strokeStyle='#fff';g.lineWidth=7;g.beginPath();g.moveTo(...q);g.lineTo(...e);g.stroke();g.strokeStyle=INK;g.lineWidth=3;g.stroke();g.fillStyle='#fff';g.beginPath();g.arc(q[0],q[1],9,0,TAU);g.fill();g.stroke();if(u>.4){g.globalAlpha=sg(u,.4,.8);g.font='700 38px Inter';const w=Math.max(g.measureText(a).width,(g.font='500 27px Inter',g.measureText(b||'').width))+36,h=b?92:58,x=cl(s>0?e[0]:e[0]-w,24,W-w-24),y=e[1]-h/2;g.fillStyle='#fffaf0';g.strokeStyle=INK;g.lineWidth=3;g.beginPath();g.roundRect(x,y,w,h,10);g.fill();g.stroke();txt(a,x+w/2,y+42,38,{halo:0});if(b)txt(b,x+w/2,y+76,27,{halo:0,w:500,c:'#4d5c68'});g.globalAlpha=1}}
function arrow(a,b,c,w){const p=P(...a),q=P(...b),an=Math.atan2(q[1]-p[1],q[0]-p[0]),l=Math.hypot(q[0]-p[0],q[1]-p[1]);if(l<6)return;g.save();g.translate(...p);g.rotate(an);const h=Math.min(w*1.5,l*.6);g.beginPath();g.moveTo(0,-w/2);g.lineTo(l-h,-w/2);g.lineTo(l-h,-w*1.15);g.lineTo(l,0);g.lineTo(l-h,w*1.15);g.lineTo(l-h,w/2);g.lineTo(0,w/2);g.closePath();g.fillStyle=c;g.strokeStyle='#fff';g.lineWidth=4;g.stroke();g.fill();g.restore()}
function scrim(){const q=g.createLinearGradient(0,0,0,640);q.addColorStop(0,BG);q.addColorStop(.66,'#dfeaeef0');q.addColorStop(1,'#dfeaee00');g.fillStyle=q;g.fillRect(0,0,W,640)}
function title(t,a,b,n,h,big,sub){const u=env(t,a,b,.3);if(u<=0)return;g.globalAlpha=u;const y=250-20*(1-u);g.font='700 34px Inter';g.letterSpacing='5px';const w=g.measureText(h).width+(n?84:44);g.letterSpacing='0px';g.fillStyle=INK;g.beginPath();g.roundRect(W/2-w/2,y-46,w,64,32);g.fill();if(n){g.fillStyle=ELE;g.beginPath();g.arc(W/2-w/2+32,y-14,24,0,TAU);g.fill();txt(n,W/2-w/2+32,y-3,31,{halo:0})}txt(h,W/2+(n?24:2),y-2,34,{halo:0,c:'#fff',ls:5});txt(big,W/2,y+122,112,{w:800,halo:18});if(sub)txt(sub,W/2,y+172,36,{w:600,c:'#3f4f5b'});g.globalAlpha=1}
// circular insets
function inset(t,a,b,at,f){if(t<=a+.02||t>=b)return;const u=Math.min(bk(sg(t,a,a+.45)),1-ss(sg(t,b-.3,b)));if(u<=0)return;const X=W/2,Y=900,R=440*Math.max(0,u),p=P(...at);g.strokeStyle=INK;g.lineWidth=4;g.beginPath();g.moveTo(...p);g.lineTo(X,Y);g.stroke();g.save();g.beginPath();g.arc(X,Y,R,0,TAU);g.fillStyle='#fbf3e2';g.fill();g.clip();g.translate(X,Y);g.scale(u,u);f();g.restore();g.beginPath();g.arc(X,Y,R,0,TAU);g.lineWidth=16;g.strokeStyle='#fff';g.stroke();g.lineWidth=5;g.strokeStyle=INK;g.stroke()}
const ql=(r,a,z,s)=>[(r*Math.cos(a)-r*Math.sin(a))*C*s,((r*Math.cos(a)+r*Math.sin(a))/2-z)*s];
const qp=(ps,c,st)=>{path(ps);g.fillStyle=c;g.fill();if(st){g.strokeStyle=st;g.lineWidth=2;g.stroke()}};
const ell=(r,z,s,c)=>{g.beginPath();g.ellipse(0,-z*s,r*1.2247*s,r*.7071*s,0,0,TAU);g.fillStyle=c;g.fill()};
const ph=(t,a,r)=>{const x=Math.max(0,t-a);return r*TAU*(x<1.2?x*x/2.4:x-.6)};
function turb(t){const s=265;g.translate(0,40);const w=-ph(t,34.2,1.15);
 for(let i=0;i<90;i++){const a=i/90*TAU,r=1.2,ww=lp(.36,.12,i/90);const p=ql(r,a+PI*.75,0,s);g.fillStyle='#33414d';g.beginPath();g.ellipse(p[0],p[1]+14,ww*s*1.1+8,ww*s*.75+8,0,0,TAU);g.fill()}
 let q=[-430,-250];g.strokeStyle='#33414d';g.lineCap='butt';const E=ql(1.2,PI*.75,0,s);g.lineWidth=170;g.beginPath();g.moveTo(-520,E[1]-60);g.lineTo(E[0]+10,E[1]);g.stroke();
 for(let i=0;i<90;i++){const a=i/90*TAU,ww=lp(.36,.12,i/90),p=ql(1.2,a+PI*.75,0,s);g.fillStyle='#3aa6e0';g.beginPath();g.ellipse(p[0],p[1]+8,ww*s*1.1-8,ww*s*.75-8,0,0,TAU);g.fill()}g.strokeStyle='#3aa6e0';g.lineWidth=136;g.beginPath();g.moveTo(-520,E[1]-60);g.lineTo(E[0]+14,E[1]);g.stroke();
 ell(.98,-.1,s,'#1f6fa6');ell(.9,-.12,s,'#174f7c');
 const on=sg(t,33.7,34.3);for(let i=0;i<110;i++){const u=(hs(i)+t*.75)%1,a=PI*.75+u*TAU*1.05+hs(i+5)*.2,r=lp(1.32,.75,u**1.3)+(hs(i+9)-.5)*.22,p=ql(r,a,.02,s),p2=ql(r+.01,a-.13,.02,s);g.strokeStyle=i%3?'#e4f7ff':'#fff';g.globalAlpha=on;g.lineWidth=5;g.lineCap='round';g.beginPath();g.moveTo(...p2);g.lineTo(...p);g.stroke();g.globalAlpha=1}
 const n=13,B=[];for(let i=0;i<n;i++){const a=w+i*TAU/n;B.push([Math.sin(a+PI/4),a])}B.sort((x,y)=>x[0]-y[0]);const hub=()=>{ell(.34,.0,s,'#5d6e7a')};let hd=0;for(const[d,a]of B){if(d>0&&!hd){hub();hd=1}const T=[],U=[];for(let j=0;j<=7;j++){const v=j/7,r=lp(.88,.26,v),b=a-v*.75;T.push(ql(r,b,.2+.08*v,s));U.unshift(ql(r,b-.18,-.18,s))}qp([...T,...U],mix('#c3d0d8','#6d808d',.5+.5*Math.cos(a)),'#33414d')}
 // shaft
 const sw=.17*1.2247*s;const gr=g.createLinearGradient(-sw,0,sw,0);gr.addColorStop(0,'#9fb0bb');gr.addColorStop(.55,'#9fb0bb');gr.addColorStop(.56,'#738692');gr.addColorStop(1,'#5d6e7a');ell(.36,.2,s,'#8b9ba6');g.fillStyle=gr;g.fillRect(-sw,-2.2*s,sw*2,1.98*s);g.beginPath();g.ellipse(0,-.22*s,sw,sw*.577,0,0,PI);g.fill();const m=((w/TAU)%1+1)%1;for(let j=0;j<5;j++){const y=-(.4+j*.4)*s,x=Math.cos(-w+j)*sw;if(Math.sin(-w+j)>0){g.fillStyle=ELE;g.fillRect(x-5,y,10,34)}}
 const f=1-sg(t,33.95,34.5);if(f<1&&f>0||t>33.9&&f>0)for(let i=0;i<24;i++){const a=hs(i)*TAU,r=(1-f)*380*(.5+hs(i+3));g.fillStyle='#fff';g.globalAlpha=f;g.beginPath();g.arc(-150+Math.cos(a)*r,30+Math.sin(a)*r*.7,14*f+3,0,TAU);g.fill();g.globalAlpha=1}}
function gen(t){const s=262;g.translate(0,20);const w=-ph(t,37.6,.55),N=36,M=16,hz=.5;const coils=(near)=>{const L=[];for(let i=0;i<N;i++){const a=i/N*TAU,d=Math.sin(a+PI/4);if((d>0)!=near)continue;L.push([d,a,i])}L.sort((x,y)=>x[0]-y[0]);for(const[d,a]of L){const h=near?-.22:hz,da=PI/N,o=1.34,n=1.1;const glow=ss(sg(t,40.6,42))*Math.max(0,Math.cos((a-w)*M/2))**2;const c=mix(COP,'#fff1a8',glow);const q=(r,b,z)=>ql(r,b,z,s);
 if(near)qp([q(o,a-da,h),q(o,a+da,h),q(o,a+da,-.42),q(o,a-da,-.42)],mix('#4d5e6b','#33414d',cl(Math.cos(a)*.5+.5)));else qp([q(n,a-da,h),q(n,a+da,h),q(n,a+da,-.3),q(n,a-da,-.3)],mix(c,'#231a2c',.15));if(!near)qp([q(n,a-da*.5,h),q(n,a+da*.5,h),q(n,a+da*.5,-.3),q(n,a-da*.5,-.3)],c);qp([q(n,a-da,h),q(n,a+da,h),q(o,a+da,h),q(o,a-da,h)],mix('#93a3ae','#7d8f9b',.5));qp([q(n,a-da*.6,h),q(n,a+da*.6,h),q(1.22,a+da*.6,h),q(1.22,a-da*.6,h)],c)}};
 ell(1.36,-.42,s,'#33414d');ell(1.1,-.3,s,'#26343f');coils(false);
 // rotor
 const R=.98;g.fillStyle='#55656f';g.beginPath();g.ellipse(0,.18*s,R*.95*1.2247*s,R*.95*.707*s,0,0,PI);g.lineTo(-R*.95*1.2247*s,-.3*s);g.ellipse(0,-.3*s,R*.95*1.2247*s,R*.95*.707*s,0,PI,0,true);g.fill();
 for(let i=0;i<M;i++){const a=w+i*TAU/M,d=Math.sin(a+PI/4);if(d<-.05)continue;const da=TAU/M*.36;const c=i%2?RED:'#3a78c9';qp([ql(R,a-da,.28,s),ql(R,a+da,.28,s),ql(R,a+da,-.2,s),ql(R,a-da,-.2,s)],mix(c,'#231a2c',.12+.15*Math.cos(a)));const p=ql(R,a,.02,s);g.save();g.translate(p[0],p[1]);if(d>.45)txt(i%2?'N':'S',0,14,40,{halo:0,c:'#fff'});g.restore()}
 ell(R,.3,s,'#a9b8c2');ell(R*.8,.3,s,'#8496a2');for(let i=0;i<M;i++){const a=w+i*TAU/M,da=TAU/M*.36;qp([ql(R,a-da,.3,s),ql(R,a+da,.3,s),ql(.82,a+da,.3,s),ql(.82,a-da,.3,s)],i%2?'#e8705f':'#6197dd')}for(let i=0;i<8;i++){const a=w+i*TAU/8;qp([ql(.2,a-.18,.31,s),ql(.8,a-.05,.31,s),ql(.8,a+.05,.31,s),ql(.2,a+.18,.31,s)],'#c6d2da')}
 const sw=.19*1.2247*s;g.fillStyle='#8b9ba6';g.fillRect(-sw,-1.0*s,sw*2,.7*s);g.beginPath();g.ellipse(0,-.3*s,sw,sw*.577,0,0,PI);g.fill();g.fillStyle='#6b7d89';g.fillRect(sw*.2,-1.0*s,sw*.8,.72*s);ell(.19,1.0,s,'#d3dde3');
 coils(true);
 const e=sg(t,41,41.6);if(e>0){for(let i=0;i<10;i++){const a=hs(Math.floor(t*12)+i)*PI+PI*.75+.0,p=ql(1.2,a,hz+.1,s);g.strokeStyle=i%2?ELE:'#fff';g.lineWidth=6;g.globalAlpha=e;g.beginPath();g.moveTo(...p);g.lineTo(p[0]+(hs(i+t*9)-.5)*50,p[1]-26);g.lineTo(p[0]+(hs(i+t*5)-.5)*50,p[1]-62);g.stroke();g.globalAlpha=1}}}
const bolt=(x,y,s,c)=>{g.save();g.translate(x,y);g.scale(s,s);path([[3,-14],[-9,3],[-1,3],[-4,14],[9,-4],[1,-4]]);g.fillStyle=c;g.fill();g.restore()};
const SUB=[["6.6 million tons of concrete…","holding back America's","largest reservoir."],["The deeper the water,","the harder it pushes.","Down here?","45,000 pounds,","on every square foot!"],["So the dam fights back","with its shape: an arch,","that shoves the force","into the canyon walls…","on a base 660 feet thick."],["Now, follow the water.","Four intake towers,","each nearly 400 feet tall,","drink from the lake."],["It plunges into steel pipes,","30 feet wide!","Falling faster, and faster,","to 85 miles an hour!"],["Then… impact!","Water slams the turbine,","spinning it 180 times a minute."],["The shaft drives a giant rotor.","Magnets sweep past copper coils…","and motion becomes electricity."],["17 main turbines.","2,000 megawatts!","Boosted to 230,000 volts,","and launched across the desert."],["And the water?","Calm again, it flows on,","down the Colorado."],["One river.","One wall.","Power for 1.3 million people."]];
const SW=[[3.28, 1.077, 1.556], [1.59, 0.73, 0.69, 1.442, 1.251], [1.05, 1.75, 1.3, 1.18, 2.321], [1.66, 0.76, 2.25, 1.297], [1.56, 1.24, 1.68, 1.458], [1.05, 1.233, 2.085], [2.16, 2.37, 1.837], [1.88, 1.52, 1.21, 2.405], [0.78, 1.518, 0.999], [0.902, 0.708, 2.248]];
function subs(t){for(let i=0;i<10;i++){if(t<S[i]||t>S[i]+D[i]+.25)continue;const w=SW[i],T=w.reduce((a,b)=>a+b);let a=S[i];for(let j=0;j<w.length;j++){const b=a+w[j]/T*D[i];if(t<b||j==w.length-1){g.font='700 50px Inter';const ww=g.measureText(SUB[i][j]).width+84,u=eo(sg(t,a,a+.14)),y=1455;g.fillStyle='#fffaf0';g.strokeStyle=INK;g.lineWidth=4;g.beginPath();g.roundRect(W/2-ww/2,y-54,ww,100,14);g.fill();g.stroke();g.globalAlpha=u;txt(SUB[i][j],W/2,y+14,50,{halo:0});g.globalAlpha=1;return}a=b}}}
const fmt=n=>Math.round(n).toLocaleString('en-US');
window.DUR=60;window.render=t=>{cam(t);g.setTransform(1,0,0,1,0,0);g.fillStyle=BG;g.fillRect(0,0,W,H);
 const o=P(0,0,-3),dx=C*k,dy=.5*k;g.fillStyle='#b9cbd3';const st=k<50?2:1;for(let i=-30;i<30;i+=st)for(let j=-30;j<30;j+=st){const x=o[0]+(i-j)*dx,y=o[1]+(i+j)*dy;if(x>0&&x<W&&y>0&&y<H)g.fillRect(x-2,y-2,4,4)}
 g.save();g.filter='blur(18px)';poly([[X0+1,-2,-4.4],[X1+1,-2,-4.4],[X1+1,Y1+1,-4.4],[X0+1,Y1+1,-4.4]],'rgba(60,80,95,.35)');g.restore();
 const h=HD*lp(.28,1,1-(1-sg(t,0,2.9))**2),wl=lp(.4,WL,ss(sg(t,1.6,4.8)));
 canyon();PY.forEach(p=>pylon(p[0],p[1],8.7));
 poly([[X0,0,2.6],[-2.2,0,2.6],[-2.2,Y1,2.6],[X0,Y1,2.6]],'#cf7a4c');poly([[-2.2,0,2.6],[-1.3,0,0],[-1.3,Y1,0],[-2.2,Y1,2.6]],'#a9573d');poly([[-1.3,0,0],[X1,0,0],[X1,Y1,0],[-1.3,Y1,0]],'#b9654a');
 const TW=[[-5.6,1.1],[-3.4,1.7],[-5.6,4.1]],tt=lp(2.6,8.1,ss(sg(t,1.6,3.6)));TW.forEach(p=>tower(p[0],p[1],2.6,tt));
 const wx=wl>2.6?X0:-1.3-.9*wl/2.6,wp=[[wx,0,wl]];for(let i=0;i<=16;i++){const y=Y1*i/16;wp.push([off(y,wl)+.05,y,wl])}wp.push([wx,Y1,wl]);poly(wp,'#6cc3e8');
 for(let i=0;i<40;i++){const u=(hs(i)+t*.03)%1,y=.3+hs(i+31)*5.5,x=lp(wx+.2,-.4,u);line([[x,y,wl],[x+.35,y,wl]],'#ffffff99',k*.025)}
 if(tt>wl)TW.forEach(p=>{tower(p[0],p[1],wl,tt);if(tt>8)cyl(p[0],p[1],8.1,8.25,.5,'#efe7d8');});
 dam(h,t);
 // dust blocks dropping in
 if(t<3)for(let i=0;i<10;i++){const u=(t*1.7+hs(i))%1,y=5.6*hs(i+Math.floor(t*1.7+hs(i))*3),z=h+ (1-u*u)*4;box(off(y,h)+.1,y,z,off(y,h)+.1+Math.min(1,th(h)*.6),y+.5,z+.42,CON)}
 section(t,h,wl);power(t);river(t);wires(t);
 scrim();
 // 1
 title(t,-1,6.5,'','HOW THE HOOVER DAM WORKS',fmt(6600000*(.28+.72*ss(sg(t,0,2.9)))),'TONS OF CONCRETE');
 pin([0.45,Y1-.0,HD],190,170,'726 FT TALL','Hoover Dam',env(t,3.3,6.5,.5));pin([-4.4,3,WL],110,70,'LAKE MEAD','largest US reservoir',env(t,4.2,6.5,.5));
 // 2
 const p2=env(t,7,12.6,.4);if(p2>0){for(let i=0;i<8;i++){const z=6.1-i*.78,L=(.25+i*.3)*bk(sg(t,7.1+i*.2,7.6+i*.2))*(1+.05*Math.sin(t*9+i))*p2;arrow([-.12-L,Y1,z],[-.08,Y1,z],mix('#ffd26b',RED,i/7),12+i*3.6)}pin([-.1,Y1,.35],-190,120,'45,000 LB / FT²','pressure at the base',env(t,10,12.6,.5))}
 title(t,6.7,12.6,'1','THE WEIGHT',fmt(45000*ss(sg(t,7.3,11.2)))+' lb','ON EVERY SQUARE FOOT AT THE BASE');
 // 3
 const p3=env(t,13.3,17.3,.4);if(p3>0){for(let i=0;i<5;i++){const y=1+i*1.15,u=bk(sg(t,13.3+i*.1,13.9+i*.1));arrow([off(y,WL)-1.7*u,y,WL+.05],[off(y,WL)-.1,y,WL+.05],'#1d5f92',20)}
  const u=ss(sg(t,14.6,16));if(u>0){const a=[];for(let i=0;i<=30;i++){const y=lp(Y1,.7,u*i/30);a.push([off(y,HD)+.22,y,HD+.03])}line(a,'#fff',24);line(a,RED,16);const e=a.at(-1);arrow(e,[e[0]+.75,e[1]-1.7,HD+.03],RED,22)}if(t>15.8){const r=(t*1.5)%1,q=P(3,-.3,7.2);g.strokeStyle=RED;g.globalAlpha=(1-r)*p3;g.lineWidth=7;g.beginPath();g.arc(q[0],q[1],20+r*90,0,TAU);g.stroke();g.globalAlpha=1}pin([3.1,-.6,8],-90,190,'CANYON WALL','takes the load',env(t,15.9,17.3,.4))}
 const p4=ss(sg(t,17.7,18.8));if(p4>0&&t<20.9){g.globalAlpha=1-sg(t,20.5,20.9);line([[0,Y1,.22],[6.35*p4,Y1,.22]],RED,9);line([[0,Y1,0],[0,Y1,.5]],RED,9);line([[6.3*p4,Y1,0],[6.3*p4,Y1,.45]],RED,9);g.globalAlpha=1;pin([2.6,Y1,.22],-190,85,'660 FT THICK','at the base',env(t,18.2,20.8,.4));pin([.4,Y1,HD],170,130,'45 FT','at the top',env(t,18.7,20.8,.4))}
 title(t,12.8,17.4,'2','THE SHAPE','ARCH','PUSHES THE FORCE INTO THE CANYON');title(t,17.6,20.6,'2','THE SHAPE','660 ft','THICK AT THE BASE');
 // 4
 title(t,20.8,26.8,'3','THE INTAKE','4 towers','EACH 395 FT TALL');pin([-3.2,Y1,5.2],250,-60,'GATES','let the water in',env(t,23.2,26.6,.4));pin([-3.2,Y1,1.6],-150,60,'TO THE PENSTOCK','',env(t,25,26.8,.4));
 // 5
 const mph=85*sg(t,27.6,32.3)**1.3;title(t,27,33.3,'4','THE DROP',fmt(mph)+' mph','PENSTOCKS UP TO 30 FT WIDE');
 if(t>27&&t<33.3){const u=env(t,27,33.3),x=W/2-300;g.globalAlpha=u;g.fillStyle='#fff';g.strokeStyle=INK;g.lineWidth=3;g.beginPath();g.roundRect(x,452,600,26,13);g.fill();g.stroke();g.fillStyle=mix(WAT,RED,mph/85);g.beginPath();g.roundRect(x+4,456,Math.max(18,592*mph/85),18,9);g.fill();g.globalAlpha=1}
 pin([3,Y1,-1.25],0,250,'STEEL PENSTOCK','tunnel in solid rock',env(t,29.4,31.6,.4));
 // 6,7
 inset(t,33.5,37.8,[9.4,Y1,-.4],()=>turb(t));inset(t,37.85,44.4,[9.4,Y1,1.1],()=>gen(t));
 title(t,33.4,37.7,'5','THE TURBINE',fmt(180*ss(sg(t,34,36.2)))+' rpm','WATER SPINS THE RUNNER');
 title(t,37.9,44.3,'6','THE GENERATOR',t<41.2?'MAGNETS':'POWER!',t<41.2?'SWEEPING PAST COPPER COILS':'MOTION BECOMES ELECTRICITY');
 const tag=(s,x,y,c,u)=>{if(u<=0)return;g.globalAlpha=u;g.font='700 34px Inter';const w=g.measureText(s).width+48;g.fillStyle=c;g.strokeStyle='#fff';g.lineWidth=5;g.beginPath();g.roundRect(x-w/2,y-34,w,56,28);g.stroke();g.fill();txt(s,x,y+6,34,{halo:0,c:'#fff'});g.globalAlpha=1};
 tag('WATER IN',215,770,'#1d5f92',env(t,34.3,37.6));tag('SHAFT',700,600,INK,env(t,35,37.6));tag('RUNNER',560,1215,'#4d5e6b',env(t,35.4,37.6));tag('ROTOR MAGNETS',540,1190,RED,env(t,39.2,44.2));tag('COPPER COILS',300,640,'#b9601f',env(t,40.2,44.2));
 // 8
 if(t<46.9)title(t,44.6,46.9,'7','THE GRID',Math.max(1,Math.round(17*sg(t,44.7,46)))+' turbines','');else if(t<48.6)title(t,46.9,48.6,'7','THE GRID','2,080 MW','GENERATING CAPACITY');else title(t,48.6,51.8,'7','THE GRID',fmt(230000*ss(sg(t,48.5,49.8)))+' V','STEPPED UP FOR THE LONG HAUL');
 if(t>44.6&&t<48.6){const e=1-sg(t,48.3,48.6);for(let i=0;i<17;i++){const u=bk(sg(t,44.75+i*.075,45+i*.075));if(u<=0)continue;const x=W/2+(i-8)*54,y=462;g.globalAlpha=e;g.save();g.translate(x,y);g.scale(u,u);g.fillStyle=t>46.9?ELE:INK;g.beginPath();g.arc(0,0,22,0,TAU);g.fill();bolt(0,0,1.15,t>46.9?INK:ELE);g.restore();g.globalAlpha=1}}
 pin([10.4,3.4,3.3],130,80,'TRANSFORMERS','boost the voltage',env(t,48.2,51.6,.4));
 // 9
 title(t,51.95,55.2,'8','THE RELEASE','CALM','BACK TO THE COLORADO RIVER');
 // 10
 title(t,55.5,61,'','HOOVER DAM','1.3 million','PEOPLE POWERED');
 if(t>56.6)for(let i=0;i<13;i++){const u=bk(sg(t,56.8+i*.08,57.1+i*.08));if(u<=0)continue;g.save();g.translate(W/2+(i-6)*62,486);g.scale(u,u);g.fillStyle=ELE;g.strokeStyle=INK;g.lineWidth=3;g.beginPath();g.arc(0,-20,11,0,TAU);g.fill();g.stroke();g.beginPath();g.roundRect(-14,-6,28,36,[14,14,4,4]);g.fill();g.stroke();g.restore()}
 if(t>57.4){const n=[['1',[-1,Y1,1.5]],['2',[1.2,Y1,2.6]],['3',[-3.2,Y1,7]],['4',[3,Y1,-1.25]],['5',[9.4,Y1,-.4]],['6',[9.4,Y1,1.6]],['7',[10.6,-1.9,11.2]],['8',[13.4,3,RL]]];n.forEach(([a,p],i)=>{const u=bk(sg(t,57.4+i*.1,57.7+i*.1)),q=P(...p);if(u<=0)return;g.fillStyle=ELE;g.strokeStyle=INK;g.lineWidth=4;g.beginPath();g.arc(q[0],q[1],25*u,0,TAU);g.fill();g.stroke();if(u>.6)txt(a,q[0],q[1]+11,31,{halo:0})});txt('SIMPLIFIED DIAGRAM · NOT TO SCALE',W/2,1560,25,{w:600,c:'#4d5c68',ls:3})}
 subs(t)};
await Promise.all([500,600,700,800].map(w=>document.fonts.load(w+' 20px Inter')));window.READY=true;
