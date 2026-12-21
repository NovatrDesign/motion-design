import os as _os
ROOT = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
# Original trainer recordings are NOT in the repo (large). Put them in audio/source/ or set AEC_SRC_DIR.
SRC_DIR = _os.environ.get('AEC_SRC_DIR', _os.path.join(ROOT, 'audio', 'source')) + '/'
WORK = _os.environ.get('AEC_WORK_DIR', _os.path.join(ROOT, 'build')) + '/'
import json,re,sys
W={}
for k in ('p1','p2'):
    ws=[]
    for s in json.load(open(f'{WORK}vo/{k}.json')):
        for a,b,t in s['w']: ws.append((a,b,re.sub(r'[^a-z0-9]','',t.lower())))
    W[k]=ws
def show(src,t0,t1):
    print(' '.join(f"{w[2]}@{w[0]:.2f}" for w in W[src] if t0<=w[0]<=t1))
if __name__=='__main__':
    src=sys.argv[1]
    for r in sys.argv[2:]:
        a,b=[float(x) for x in r.split('-')]; print('==',r); show(src,a,b)
