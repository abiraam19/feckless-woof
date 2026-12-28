"""listens to the cleaned clips and compares word times with the timeline"""
import json,re,sys,librosa;from faster_whisper import WhisperModel
a=WhisperModel('small.en',compute_type='int8',cpu_threads=4);J=json.load(open('timeline.json'))
f=sys.argv[1] if len(sys.argv)>1 else None
for s,l in zip(J['seg'],J['lines']):
    g,_=a.transcribe(librosa.load(f"dub2/{s['p']}.wav",sr=16000)[0],word_timestamps=True,language='en');W=[(w.word.strip(),w.start+s['at']) for x in g for w in x.words];n=lambda q:re.sub('[^a-z]','',q.lower());o=[]
    for w,t in W:
        c=[abs(t-v) for q,v in zip(l['t'],l['w']) if n(q)==n(w) and n(w)]
        if c:o.append(min(c))
    print(s['p'],'worst word time error',round(max(o),2),'|',' '.join(w for w,_ in W))
