// Living sea chart: flowing depth lines, chart grid, soft light, wake. Everything drifts with uniform t.
import{T,S}from'../lib.js';
export function seaChart(o={}){const U={t:{value:0},wk:{value:o.wake??1}};const mt=new T.ShaderMaterial({uniforms:U,vertexShader:`varying vec3 w;void main(){vec4 p=modelMatrix*vec4(position,1.);w=p.xyz;gl_Position=projectionMatrix*viewMatrix*p;}`,fragmentShader:`
precision highp float;varying vec3 w;uniform float t,wk;
float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*f*(f*(f*6.-15.)+10.);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+1.),f.x),f.y);}
float fb(vec2 p){return n(p)*.6+n(p*2.03+7.)*.28+n(p*4.1+3.)*.12;}
float ln(float v,float k){float d=abs(fract(v)-.5),e=fwidth(v);return 1.-smoothstep(k*e,(k+1.1)*e,.5-d);}
void main(){vec2 p=w.xz;vec2 q=p+vec2(t*.16,0.);
 float d=fb(q*.17+vec2(sin(t*.07)*.35,t*.022));
 vec3 deep=vec3(.012,.115,.27),mid=vec3(.015,.29,.48),sh=vec3(.06,.55,.66);vec3 c=mix(deep,mid,smoothstep(.22,.52,d));c=mix(c,sh,smoothstep(.5,.78,d));
 float bands=floor(d*18.)/18.;c=mix(c,c*(.82+bands*.5),.75);
 c=mix(c,vec3(.55,.9,.95),ln(d*18.,.35)*.26);c=mix(c,vec3(.8,1.,1.),ln(d*4.5,.8)*.36);
 float g=max(ln(q.x*.5,.15),ln(p.y*.5,.15));c=mix(c,vec3(.75,.95,1.),g*.12);
 // glints
 float s=n(vec2(q.x*2.2+t*.12,p.y*9.-t*.22))*n(vec2(q.x*5.-t*.2,p.y*14.+t*.1));c+=vec3(.5,.8,.85)*smoothstep(.62,.8,s)*.32;
 // wake: foam along the hull, two spreading arms and a churned trail
 float x=7.3-p.x,z=abs(p.y);float hb=.97*pow(clamp(1.-pow(clamp((p.x-3.1)/4.25,0.,1.),2.2),0.,1.),.78);
 float nz=n(vec2(p.x*3.+t*1.1,p.y*6.)),nz2=n(vec2(p.x*7.+t*2.,p.y*11.));
 if(x>-.3&&wk>0.){float arm=.25+x*.2;float a=exp(-pow((z-arm-(nz-.5)*.3)/(.05+x*.012),2.))*exp(-x*.11);c=mix(c,vec3(.93,1.,1.),a*.75*smoothstep(-.1,.6,x));
  if(p.x>-7.3)c=mix(c,vec3(.95,1.,1.),smoothstep(.2+.12*nz,0.,z-hb)*(.35+.6*nz2)*.9);
  else{float b=-7.3-p.x;float tr=smoothstep(1.+b*.04,.35,z)*exp(-b*.09);c=mix(c,vec3(.86,.99,1.),tr*(.25+.75*smoothstep(.35,.7,nz*.6+nz2*.4))*.85);}}
 // drifting cloud shadow
 float cl=smoothstep(.5,.72,fb(p*.11+vec2(-t*.03,40.+t*.012)));c*=1.-.28*cl;
 gl_FragColor=vec4(pow(c,vec3(1.26)),1.);}`});
 const q=new T.Mesh(new T.PlaneGeometry(120,120),mt);q.rotation.x=-Math.PI/2;S.add(q);
 const sm=new T.Mesh(new T.PlaneGeometry(120,120),new T.ShadowMaterial({color:'#001a33',opacity:.42}));sm.rotation.x=-Math.PI/2;sm.position.y=.004;sm.receiveShadow=true;S.add(sm);return U}
