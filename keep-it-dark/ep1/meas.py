import soundfile as sf,numpy as np,json
x,r=sf.read('out/mix.wav');T=json.load(open('timeline.json'));db=lambda y:20*np.log10(np.sqrt((y**2).mean())+1e-9)
for n,a,z in T['SH']:
    y=x[int(a*r):int(z*r)];w=int(.1*r);q=[db(y[i:i+w]) for i in range(0,len(y)-w,w)];print(f'{n:9}{a:6.1f} mean {db(y):6.1f} loudest {max(q):6.1f} quietest {min(q):6.1f}')
