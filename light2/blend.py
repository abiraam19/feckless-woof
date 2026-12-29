import soundfile as sf,numpy as np
f='/home/user/feckless-woof/light2/out/mix.wav';x,sr=sf.read(f);n=int(.004*sr);j=x[0]-x[-1];x[-n:]+=np.linspace(0,1,n)[:,None]*j;sf.write(f,x,sr,subtype='PCM_24');print('join step',abs(j).max().round(4),'->',abs(x[0]-x[-1]).max().round(4),len(x)/sr)
