# general flash check (WCAG 2.3.1 style): pairs of opposite luminance changes >=10% of white over >=25% of the picture, in any one second
import subprocess,numpy as np,sys
def go(f,ss=0,t=999):
    r=subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-t',str(t),'-i',f,'-vf','scale=4:7:flags=area','-pix_fmt','gray','-f','rawvideo','-'],capture_output=True).stdout
    a=(np.frombuffer(r,np.uint8).reshape(-1,7*4)/255.)**2.2;n,m=a.shape
    ext=a[0].copy();dr=np.zeros(m);T=np.zeros((n,m),bool)
    for i in range(1,n):
        x=a[i];up=(x-ext>=.08);dn=(ext-x>=.08)
        ch=(up&(dr<=0))|(dn&(dr>=0));T[i]=ch;dr=np.where(up,1,np.where(dn,-1,dr));ext=np.where(up|dn,x,np.where(dr>0,np.maximum(ext,x),np.where(dr<0,np.minimum(ext,x),ext)))
    c=np.cumsum(T,0);w=c[60:]-c[:-60];area=(w>=7).mean(1);return area   # share of picture with more than 3 flashes in that second
f=sys.argv[1];A=go(f);i=np.argsort(-A)[:1];print(f[-40:],'worst share',A.max().round(3),'at',(i/60).round(1),'seconds over 10%:',sorted({int(x/60) for x in np.where(A>.1)[0]}),'over 25%:',sorted({int(x/60) for x in np.where(A>.25)[0]}))
