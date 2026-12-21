import sys, subprocess, numpy as np, json
from faster_whisper import WhisperModel
m=WhisperModel('base.en',device='cpu',compute_type='int8',cpu_threads=2)
p,out=sys.argv[1],sys.argv[2]
b=subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout
a=np.frombuffer(b,np.int16).astype(np.float32)/32768
segs,_=m.transcribe(a,beam_size=1,word_timestamps=True,vad_filter=False)
res=[]
for s in segs:
    res.append({'s':s.start,'e':s.end,'t':s.text,'w':[(w.start,w.end,w.word) for w in s.words]})
    json.dump(res,open(out,'w'))
