import os as _os
ROOT = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
# Original trainer recordings are NOT in the repo (large). Put them in audio/source/ or set AEC_SRC_DIR.
SRC_DIR = _os.environ.get('AEC_SRC_DIR', _os.path.join(ROOT, 'audio', 'source')) + '/'
WORK = _os.environ.get('AEC_WORK_DIR', _os.path.join(ROOT, 'build')) + '/'
import json,subprocess,numpy as np,sys
from faster_whisper import WhisperModel
m=WhisperModel('base.en',device='cpu',compute_type='int8',cpu_threads=2)
name=sys.argv[1]
rows=json.load(open(f'{WORK}out/{name}_rows.json'))
b=subprocess.run(['ffmpeg','-v','error','-i',f'{WORK}out/{name}.wav','-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout
a=np.frombuffer(b,np.int16).astype(np.float32)/32768
for r in rows:
  if r['type']!='Trainer': continue
  for edge,t in (('IN',r['tl_in']),('OUT',r['tl_out'])):
    if edge=='IN': seg=a[int(t*16000):int((t+3)*16000)]
    else: seg=a[int(max(0,t-3)*16000):int(t*16000)]
    s,_=m.transcribe(seg,beam_size=1)
    print(edge, round(t,1), '|', ' '.join(x.text.strip() for x in s), '|', r['what'][:40])
