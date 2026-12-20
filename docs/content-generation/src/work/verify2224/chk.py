import os,sys; _HERE=os.path.dirname(os.path.abspath(__file__)); SMM_ROOT=os.environ.get('SMM_ROOT') or sys.exit('Set SMM_ROOT to the SMM working folder (see README)')
import sys,os,subprocess
sys.path.insert(0,os.path.join(_HERE,'../../kit')); import kit
D=SMM_ROOT+'/program/m/d/'
W=SMM_ROOT+'/work/verify2224/'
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
