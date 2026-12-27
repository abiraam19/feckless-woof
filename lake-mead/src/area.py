import numpy as np;from scipy import ndimage as nd
from PIL import Image
k=(70000/2000)**2/4046.86
for n in('new','old_20000316'):
    r,g,b=np.load(n+'.npy').astype(float);print(n,'empty',(r==0).mean().round(3),[round(np.percentile(r[r>0],p)) for p in(1,3,5,10,50)])
    m=(r<(1050 if n=='new' else 45))&(b>=r*.9)&(r>0) if n!='new' else (r<900)&(r>0);m=nd.binary_opening(m,iterations=1);l,c=nd.label(m);s=np.array(nd.sum(m,l,range(1,c+1)));i=np.argsort(s)[::-1][:6];print([round(x*k) for x in s[i]],'acres')
    M=np.isin(l,[j+1 for j in i[:3]]);np.save('m_'+n+'.npy',M);Image.fromarray((M*255).astype('uint8')).resize((600,600)).save('m_'+n+'.png')
