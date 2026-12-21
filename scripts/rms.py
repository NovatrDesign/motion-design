import os as _os
ROOT = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
# Original trainer recordings are NOT in the repo (large). Put them in audio/source/ or set AEC_SRC_DIR.
SRC_DIR = _os.environ.get('AEC_SRC_DIR', _os.path.join(ROOT, 'audio', 'source')) + '/'
WORK = _os.environ.get('AEC_WORK_DIR', _os.path.join(ROOT, 'build')) + '/'
import subprocess,numpy as np,sys
src={'P1':SRC_DIR+'C1534___C1535_audio.mp3','P2':SRC_DIR+'C1536_audio.mp3'}
for arg in sys.argv[1:]:
    k,r=arg.split(':'); a0,a1=map(float,r.split('-'))
    b=subprocess.run(['ffmpeg','-v','error','-i',src[k],'-ss',str(a0),'-t',str(a1-a0),'-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout
    a=np.frombuffer(b,np.float32)
    print(arg,' '.join(f"{a0+i/48000:.2f}:{int(1000*float(np.sqrt(np.mean(a[i:i+960]**2))))}" for i in range(0,len(a),960)))
