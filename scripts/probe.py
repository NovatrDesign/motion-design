import os as _os
ROOT = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
# Original trainer recordings are NOT in the repo (large). Put them in audio/source/ or set AEC_SRC_DIR.
SRC_DIR = _os.environ.get('AEC_SRC_DIR', _os.path.join(ROOT, 'audio', 'source')) + '/'
WORK = _os.environ.get('AEC_WORK_DIR', _os.path.join(ROOT, 'build')) + '/'
import subprocess,numpy as np,sys
from faster_whisper import WhisperModel
m=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=2)
src={'P1':SRC_DIR+'C1534___C1535_audio.mp3','P2':SRC_DIR+'C1536_audio.mp3'}
for arg in sys.argv[1:]:
    k,r=arg.split(':'); a0,a1=map(float,r.split('-'))
    b=subprocess.run(['ffmpeg','-v','error','-i',src[k],'-ss',str(a0),'-t',str(a1-a0),'-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout
    a=np.concatenate([np.zeros(8000,np.float32),np.frombuffer(b,np.int16).astype(np.float32)/32768,np.zeros(8000,np.float32)])
    s,_=m.transcribe(a,beam_size=3,language='en')
    print(arg,'|',' '.join(x.text.strip() for x in s))
