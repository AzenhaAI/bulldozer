import sys,os,subprocess
sys.path.insert(0,'/tmp/claude-0/s/610387975501/scratchpad/kit'); import kit
D='/tmp/claude-0/s/610387975501/scratchpad/program/m/d/'
W='/tmp/claude-0/s/610387975501/scratchpad/work/verify2224/'
from PIL import Image
for f in sorted(os.listdir(D)):
    if not f[:4] in('1222','1223','1224') or f.endswith('.end.png'): continue
    p=D+f; sz=os.path.getsize(p)/1e6
    if f.endswith('.mp4'):
        lf=W+f+'.last.png'
        subprocess.run(['ffmpeg','-y','-loglevel','error','-sseof','-0.5','-i',p,'-frames:v','1','-update','1',lf])
        print(f, round(sz,2), kit.probe(p), kit.qr_check(lf))
    else:
        im=Image.open(p); 
        try: q=kit.qr_check(p)
        except Exception as e: q=repr(e)
        print(f, round(sz,2), im.size, q)
