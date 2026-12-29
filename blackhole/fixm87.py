import numpy as np
from PIL import Image,ImageFilter,ImageDraw
from scipy.ndimage import gaussian_filter as g
i=Image.open('/tmp/claude-0/s/994882149402/scratchpad/bh/n_PIA23122.jpg').convert('RGB').crop((610,0,1640,1814));m=Image.new('L',i.size,0);d=ImageDraw.Draw(m);a=np.asarray(i).astype(float);k=3226/590
d.rectangle([384,743,701,1060],outline=255,width=22)
for q in((137,97),(192,234)):d.line([((643-405)*k-610,q[0]*k),((760-405)*k-610,q[1]*k)],fill=255,width=30)
M=np.asarray(m)[...,None]/255.;f=np.stack([g(a[...,c]*(1-M[...,0]),15)/np.maximum(g(1-M[...,0],15),1e-3) for c in range(3)],2);S=np.asarray(m.filter(ImageFilter.GaussianBlur(4)),float)[...,None]/255
n=np.random.default_rng(1).normal(0,2.5,a.shape[:2])[...,None]
Image.fromarray((a*(1-S)+(f+n)*S).clip(0,255).astype('uint8')).save('photos/m87.jpg',quality=93)
