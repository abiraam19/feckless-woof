# every frame comes from the newest clip that holds it (patch before segment) -> one film
import glob,os,subprocess,json,sys
N=round(json.load(open('timeline.json'))['D']*30);C=[]
for f in glob.glob('out/seg/?????.mp4')+glob.glob('out/patch/*_?????.mp4'):
    n=int(subprocess.run(['ffprobe','-v','error','-count_packets','-show_entries','stream=nb_read_packets','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip().strip(','));C.append((os.path.getmtime(f)+(1e9 if 'patch' in f else 0),int(f[-9:-4]),n,f))
own=[max((c for c in C if c[1]<=i<c[1]+c[2]),default=None) for i in range(N)];assert None not in own,own.index(None)
R=[];s=0
for i in range(1,N+1):
    if i==N or own[i]!=own[s]:R.append((own[s][3],s-own[s][1],i-own[s][1]));s=i
a=[];g=''
for k,(f,x,y) in enumerate(R):a+=['-i',f];g+=f'[{k}:v]trim=start_frame={x}:end_frame={y},setpts=PTS-STARTPTS[v{k}];'
g+=''.join(f'[v{k}]' for k in range(len(R)))+f'concat=n={len(R)}:v=1[v]';print(len(R),'pieces')
subprocess.run(['ffmpeg','-v','error','-y',*a,'-i','out/mix.wav','-filter_complex',g,'-map','[v]','-map',f'{len(R)}:a','-t',str(N/30),'-c:v','libx264','-preset','medium','-crf','18','-maxrate','14M','-bufsize','28M','-profile:v','high','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','256k','-movflags','+faststart',sys.argv[1]],check=True)
print(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration,size:stream=codec_name,width,height,nb_frames','-of','csv',sys.argv[1]],capture_output=True,text=True).stdout)
