"""Pictures + the science: which parts of the picture the telescopes really measured on 6 April 2017, and what that alone looks like."""
import numpy as np,math,json
from PIL import Image
S='/tmp/claude-0/s/994882149402/scratchpad/bh/'
Image.open(S+'a.jpg').convert('RGB').resize((1600,1600),1).save('photos/ring.jpg',quality=95)
for a,b in(('earth-blue-marble.jpg','day'),('earth-night.jpg','night')):Image.open(S+a).convert('RGB').save(f'photos/{b}.jpg',quality=93)
Image.open(S+'clouds.png').convert('RGBA').split()[3].resize((2048,1024)).save('photos/clouds.jpg',quality=88)
Image.open(S+'n_PIA00405.jpg').convert('RGB').save('photos/moon.jpg',quality=93)
i=Image.open(S+'n_PIA23122.jpg').convert('RGB');i.crop((0,0,3226,1814)).save('photos/m87wide.jpg',quality=92)
ST=dict(ALMA=(-23.029,-67.755),LMT=(18.986,-97.315),SMT=(32.702,-109.891),SMA=(19.824,-155.478),IRAM=(37.066,-3.393))
R=6371;P={k:R*np.array([math.cos(math.radians(a))*math.cos(math.radians(o)),math.cos(math.radians(a))*math.sin(math.radians(o)),math.sin(math.radians(a))]) for k,(a,o) in ST.items()}
RA,DE=187.7059,12.3911;JD=2457849.5
sub=lambda h:(RA-(280.46061837+360.98564736629*(JD+h/24-2451545))+180)%360-180
UV=[];best=0;pr=[]
for h in np.arange(-0.0,9.5,.05):
    lo=math.radians(sub(h));de=math.radians(DE);s=np.array([math.cos(de)*math.cos(lo),math.cos(de)*math.sin(lo),math.sin(de)]);e=np.array([-math.sin(lo),math.cos(lo),0]);n=np.cross(s,e)
    up=[k for k in P if P[k]@s/R>math.sin(math.radians(10))]
    if abs(h%1)<.01:pr.append((round(h),round(math.degrees(lo)),up))
    for a in up:
        for b in up:
            if a!=b:d=P[b]-P[a];UV.append((d@e,d@n));best=max(best,math.hypot(d@e,d@n))
print(pr);print('longest projected pair km',round(best))
# measured points only -> picture
N=512;im=np.asarray(Image.open(S+'a.jpg').convert('L').resize((N,N),1),float);im-=np.percentile(im,20);im=im.clip(0)
fov=4320/ (4320) *128e-6/3600*math.pi/180   # the released picture is about 128 microarcseconds wide
F=np.fft.fftshift(np.fft.fft2(np.fft.ifftshift(im)));M=np.zeros((N,N));lam=1.3e-6 # km
for u,v in UV:
    x=int(round(N/2+u/lam*fov));y=int(round(N/2-v/lam*fov))
    if 0<=x<N and 0<=y<N:M[y,x]=1
M[N//2,N//2]=1;print('cells measured',int(M.sum()),'of a disc of',int(math.pi*(best/lam*fov)**2))
d=np.fft.fftshift(np.fft.ifft2(np.fft.ifftshift(F*M))).real;d=(d-d.min())/(d.max()-d.min())
def col(d):
    d=d.clip(0,1);r=(d*2.6).clip(0,1);g=((d-.33)*1.9).clip(0,1);b=((d-.72)*3.4).clip(0,1);return Image.fromarray((np.dstack([r,g,b])*255).astype('uint8'))
col(d**1.25).resize((900,900),3).save('photos/dirty.jpg',quality=93)
